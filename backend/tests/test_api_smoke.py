import os

os.environ.setdefault("DATABASE_URL", "sqlite:///:memory:")
os.environ.setdefault("SECRET_KEY", "test-secret")

from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
from app.models import Allergen, DietaryPreference, Dish, ProductEvent, Restaurant
from app.services.ai_parser import parse_dish_allergens


def _make_test_db():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(bind=engine)
    return sessionmaker(autocommit=False, autoflush=False, bind=engine)


def _seed_reference_data(db):
    peanut = Allergen(code="peanuts", name="Peanuts")
    milk = Allergen(code="milk", name="Milk")
    vegetarian = DietaryPreference(code="vegetarian", name="Vegetarian")
    restaurant = Restaurant(name="Test Kitchen", vendor_type="restaurant")
    db.add_all([peanut, milk, vegetarian, restaurant])
    db.flush()

    safe_dish = Dish(
        restaurant_id=restaurant.id,
        name="Tomato Soup",
        description="Tomato, basil, olive oil",
        is_active=True,
    )
    unsafe_dish = Dish(
        restaurant_id=restaurant.id,
        name="Peanut Noodles",
        description="Noodles with peanut sauce",
        is_active=True,
        allergens=[peanut],
    )
    db.add_all([safe_dish, unsafe_dish])
    db.commit()


def _client():
    TestingSessionLocal = _make_test_db()

    with TestingSessionLocal() as db:
        _seed_reference_data(db)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    return TestClient(app), TestingSessionLocal


def test_profile_upsert_and_history_smoke():
    client, TestingSessionLocal = _client()
    try:
        created = client.post("/api/profile/users", json={"email": "user@example.com"}).json()

        response = client.put(
            f"/api/profile/{created['id']}",
            json={"allergen_codes": ["peanuts"], "dietary_preference_codes": [], "notes": "No peanuts"},
        )

        assert response.status_code == 200
        assert response.json()["allergen_codes"] == ["peanuts"]

        history = client.get(f"/api/profile/{created['id']}/history")
        assert history.status_code == 200
        assert history.json()["items"] == []

        lookup = client.get("/api/profile/lookup/by-identity?email=user@example.com")
        assert lookup.status_code == 200
        assert lookup.json()["user_id"] == created["id"]

        with TestingSessionLocal() as db:
            events = list(db.scalars(select(ProductEvent).where(ProductEvent.event_name == "profile_saved")).all())
        assert len(events) == 1
    finally:
        app.dependency_overrides.clear()


def test_search_strictly_filters_profile_allergens():
    client, TestingSessionLocal = _client()
    try:
        created = client.post("/api/profile/users", json={"email": "safe@example.com"}).json()
        client.put(
            f"/api/profile/{created['id']}",
            json={"allergen_codes": ["peanuts"], "dietary_preference_codes": []},
        )

        response = client.get(f"/api/search?user_id={created['id']}&q=Peanut&limit=10")

        assert response.status_code == 200
        payload = response.json()
        assert payload["total"] == 0
        assert "NO_SAFE_MATCHES" in payload["warnings"]
        assert payload["suggestions"]

        with TestingSessionLocal() as db:
            events = list(db.scalars(select(ProductEvent).where(ProductEvent.event_name == "search_executed")).all())
        assert len(events) == 1
    finally:
        app.dependency_overrides.clear()


def test_allergen_parser_detects_reference_codes_and_names():
    allergens = [
        Allergen(code="peanuts", name="Peanuts"),
        Allergen(code="milk", name="Milk"),
        Allergen(code="fish", name="Fish"),
    ]

    detected = parse_dish_allergens("Noodles with peanut sauce and milk", allergens)

    assert detected == ["milk", "peanuts"]


def test_tilda_profile_webhook_contract():
    client, TestingSessionLocal = _client()
    try:
        response = client.post(
            "/api/webhooks/tilda/profile",
            json={
                "email": "tilda@example.com",
                "external_id": "tilda-1",
                "full_name": "Tilda User",
                "allergen_codes": ["milk"],
                "dietary_preference_codes": [],
                "notes": "Webhook profile",
            },
        )

        assert response.status_code == 200
        payload = response.json()
        assert payload["email"] == "tilda@example.com"
        assert payload["allergen_codes"] == ["milk"]

        with TestingSessionLocal() as db:
            events = list(db.scalars(select(ProductEvent).where(ProductEvent.event_name == "profile_saved")).all())
        assert events[-1].payload_json["source"] == "tilda_webhook"
    finally:
        app.dependency_overrides.clear()


def test_tilda_profile_webhook_accepts_form_payload():
    client, TestingSessionLocal = _client()
    try:
        response = client.post(
            "/api/webhooks/tilda/profile",
            data={
                "email": "form@example.com",
                "full_name": "Form User",
                "tilda_member_id": "member-42",
                "allergen_codes": "peanuts,milk",
                "dietary_preference_codes": "vegetarian",
                "notes": "Form profile",
            },
        )

        assert response.status_code == 200
        payload = response.json()
        assert payload["external_id"] == "member-42"
        assert payload["allergen_codes"] == ["milk", "peanuts"]
        assert payload["dietary_preference_codes"] == ["vegetarian"]

        with TestingSessionLocal() as db:
            events = list(db.scalars(select(ProductEvent).where(ProductEvent.event_name == "profile_saved")).all())
        assert events[-1].payload_json["source"] == "tilda_webhook"
    finally:
        app.dependency_overrides.clear()


def test_tilda_order_webhook_creates_mock_order_event():
    client, TestingSessionLocal = _client()
    try:
        created = client.post(
            "/api/profile/users",
            json={"email": "buyer@example.com", "external_id": "buyer-1"},
        ).json()

        response = client.post(
            "/api/webhooks/tilda/order",
            json={
                "email": "buyer@example.com",
                "external_id": "buyer-1",
                "dish_id": 10,
                "dish_name": "Tomato Soup",
                "restaurant_name": "Test Kitchen",
                "quantity": 2,
                "comment": "Demo order",
            },
        )

        assert response.status_code == 201
        payload = response.json()
        assert payload["event_name"] == "mock_order_created"
        assert payload["status"] == "mock_received"
        assert payload["user_id"] == created["id"]

        with TestingSessionLocal() as db:
            events = list(db.scalars(select(ProductEvent).where(ProductEvent.event_name == "mock_order_created")).all())
        assert events[-1].payload_json["dish_name"] == "Tomato Soup"
        assert events[-1].payload_json["quantity"] == 2
    finally:
        app.dependency_overrides.clear()


def test_recommendations_exclude_unsafe_dishes():
    client, TestingSessionLocal = _client()
    try:
        created = client.post("/api/profile/users", json={"email": "rec@example.com"}).json()
        client.put(
            f"/api/profile/{created['id']}",
            json={"allergen_codes": ["peanuts"], "dietary_preference_codes": []},
        )

        response = client.get(f"/api/recommendations?user_id={created['id']}&limit=10")

        assert response.status_code == 200
        payload = response.json()
        names = [item["dish_name"] for item in payload["items"]]
        assert "Tomato Soup" in names
        assert "Peanut Noodles" not in names
        assert payload["items"][0]["safety_warnings"]
    finally:
        app.dependency_overrides.clear()


def test_api_metrics_summary():
    client, _ = _client()
    try:
        response = client.post(
            "/api/events",
            json={
                "event_name": "api_request_completed",
                "payload": {
                    "method": "GET",
                    "path": "/api/search",
                    "status_code": 200,
                    "duration_ms": 120.5,
                },
            },
        )
        assert response.status_code == 201

        summary = client.get("/api/events/metrics/summary")

        assert summary.status_code == 200
        payload = summary.json()
        assert payload["total_requests"] == 1
        assert payload["success_rate"] == 1.0
        assert payload["avg_duration_ms"] == 120.5
    finally:
        app.dependency_overrides.clear()
