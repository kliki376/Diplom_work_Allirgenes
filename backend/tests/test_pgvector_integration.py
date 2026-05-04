import os

import pytest
from sqlalchemy import create_engine, select, text
from sqlalchemy.orm import sessionmaker

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")
RUN_PGVECTOR_TESTS = os.getenv("RUN_PGVECTOR_TESTS") == "1"

pytestmark = pytest.mark.skipif(
    not RUN_PGVECTOR_TESTS or not TEST_DATABASE_URL,
    reason="Set RUN_PGVECTOR_TESTS=1 and TEST_DATABASE_URL to run pgvector integration tests",
)

from app.database import Base
from app.models import Allergen, Dish, Restaurant
from app.services.vector_search import search_dishes


def _embedding(first_value: float) -> list[float]:
    return [first_value] + [0.0] * 1535


@pytest.fixture()
def db_session():
    engine = create_engine(TEST_DATABASE_URL, pool_pre_ping=True)
    with engine.begin() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    with TestingSessionLocal() as db:
        yield db

    Base.metadata.drop_all(bind=engine)
    engine.dispose()


def test_pgvector_search_orders_by_embedding_and_excludes_allergens(db_session):
    peanut = Allergen(code="peanuts", name="Peanuts")
    restaurant = Restaurant(name="Vector Kitchen", vendor_type="restaurant")
    db_session.add_all([peanut, restaurant])
    db_session.flush()

    safe = Dish(
        restaurant_id=restaurant.id,
        name="Safe Vector Soup",
        description="Tomato and herbs",
        embedding=_embedding(1.0),
        is_active=True,
    )
    far = Dish(
        restaurant_id=restaurant.id,
        name="Far Vector Bowl",
        description="Rice and vegetables",
        embedding=_embedding(0.1),
        is_active=True,
    )
    unsafe = Dish(
        restaurant_id=restaurant.id,
        name="Unsafe Peanut Bowl",
        description="Peanut sauce",
        embedding=_embedding(0.99),
        allergens=[peanut],
        is_active=True,
    )
    db_session.add_all([safe, far, unsafe])
    db_session.commit()

    results = search_dishes(
        db=db_session,
        query_text="",
        excluded_allergen_ids=[peanut.id],
        limit=3,
        query_embedding=_embedding(1.0),
    )

    assert [dish.name for dish in results] == ["Safe Vector Soup", "Far Vector Bowl"]
