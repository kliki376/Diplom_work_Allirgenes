from sqlalchemy import select

from app.database import SessionLocal
from app.models import Allergen, DietaryPreference, Dish, Restaurant, User, UserProfile


EU_ALLERGENS = [
    ("celery", "Celery"),
    ("cereals_gluten", "Cereals containing gluten"),
    ("crustaceans", "Crustaceans"),
    ("eggs", "Eggs"),
    ("fish", "Fish"),
    ("lupin", "Lupin"),
    ("milk", "Milk"),
    ("molluscs", "Molluscs"),
    ("mustard", "Mustard"),
    ("peanuts", "Peanuts"),
    ("sesame", "Sesame"),
    ("soybeans", "Soybeans"),
    ("sulphites", "Sulphur dioxide and sulphites"),
    ("tree_nuts", "Tree nuts"),
]

DIETARY_PREFERENCES = [
    ("vegan", "Vegan"),
    ("vegetarian", "Vegetarian"),
    ("keto", "Keto"),
    ("halal", "Halal"),
]

DEMO_RESTAURANTS = [
    {
        "name": "Green Bowl",
        "vendor_type": "restaurant",
        "dishes": [
            {
                "name": "Tomato Basil Soup",
                "description": "Tomato, basil, olive oil, vegetable broth",
                "allergens": [],
            },
            {
                "name": "Quinoa Avocado Bowl",
                "description": "Quinoa, avocado, cucumber, herbs, lemon dressing",
                "allergens": [],
            },
            {
                "name": "Sesame Tofu Salad",
                "description": "Tofu, sesame dressing, greens, cucumber, soy sauce",
                "allergens": ["sesame", "soybeans"],
            },
        ],
    },
    {
        "name": "Asian Street",
        "vendor_type": "restaurant",
        "dishes": [
            {
                "name": "Peanut Noodles",
                "description": "Noodles, peanut sauce, soy sauce, scallions",
                "allergens": ["peanuts", "soybeans", "cereals_gluten"],
            },
            {
                "name": "Shrimp Rice Bowl",
                "description": "Rice, shrimp, vegetables, ginger sauce",
                "allergens": ["crustaceans"],
            },
            {
                "name": "Chicken Rice Soup",
                "description": "Chicken, rice, carrots, herbs, clear broth",
                "allergens": [],
            },
        ],
    },
    {
        "name": "Nordic Fish",
        "vendor_type": "restaurant",
        "dishes": [
            {
                "name": "Grilled Salmon",
                "description": "Salmon, lemon, herbs, olive oil",
                "allergens": ["fish"],
            },
            {
                "name": "Creamy Cod Chowder",
                "description": "Cod, milk cream, potato, celery",
                "allergens": ["fish", "milk", "celery"],
            },
            {
                "name": "Buckwheat Mushroom Plate",
                "description": "Buckwheat, mushrooms, onion, parsley",
                "allergens": [],
            },
        ],
    },
    {
        "name": "Bakery Lab",
        "vendor_type": "bakery",
        "dishes": [
            {
                "name": "Almond Croissant",
                "description": "Wheat pastry, almond cream, butter, egg glaze",
                "allergens": ["tree_nuts", "cereals_gluten", "milk", "eggs"],
            },
            {
                "name": "Berry Oat Cup",
                "description": "Oats, berries, coconut yogurt, maple syrup",
                "allergens": ["cereals_gluten"],
            },
        ],
    },
]

DEMO_USER = {
    "email": "demo@example.com",
    "external_id": "tilda-demo-1",
    "full_name": "Demo User",
    "allergen_codes": ["peanuts", "milk"],
    "diet_codes": ["vegetarian"],
    "notes": "Demo profile: avoid peanuts and milk.",
}


def upsert_allergens() -> None:
    with SessionLocal() as db:
        for code, name in EU_ALLERGENS:
            exists = db.scalar(select(Allergen).where(Allergen.code == code))
            if not exists:
                db.add(Allergen(code=code, name=name))
        db.commit()


def upsert_dietary_preferences() -> None:
    with SessionLocal() as db:
        for code, name in DIETARY_PREFERENCES:
            exists = db.scalar(select(DietaryPreference).where(DietaryPreference.code == code))
            if not exists:
                db.add(DietaryPreference(code=code, name=name))
        db.commit()


def upsert_demo_restaurants_and_dishes() -> None:
    with SessionLocal() as db:
        allergens_by_code = {item.code: item for item in db.scalars(select(Allergen)).all()}

        for restaurant_data in DEMO_RESTAURANTS:
            restaurant = db.scalar(select(Restaurant).where(Restaurant.name == restaurant_data["name"]))
            if not restaurant:
                restaurant = Restaurant(name=restaurant_data["name"], vendor_type=restaurant_data["vendor_type"])
                db.add(restaurant)
                db.flush()
            else:
                restaurant.vendor_type = restaurant_data["vendor_type"]
                restaurant.is_active = True

            for dish_data in restaurant_data["dishes"]:
                dish = db.scalar(
                    select(Dish).where(Dish.restaurant_id == restaurant.id, Dish.name == dish_data["name"])
                )
                if not dish:
                    dish = Dish(restaurant_id=restaurant.id, name=dish_data["name"], is_active=True)
                    db.add(dish)
                    db.flush()

                dish.description = dish_data["description"]
                dish.is_active = True
                dish.allergens = [allergens_by_code[code] for code in dish_data["allergens"]]
                dish.allergen_confidence = 0.95 if dish_data["allergens"] else 1.0

        db.commit()


def upsert_demo_user() -> None:
    with SessionLocal() as db:
        user = db.scalar(select(User).where(User.email == DEMO_USER["email"]))
        if not user:
            user = User(
                email=DEMO_USER["email"],
                external_id=DEMO_USER["external_id"],
                full_name=DEMO_USER["full_name"],
            )
            db.add(user)
            db.flush()

        user.external_id = DEMO_USER["external_id"]
        user.full_name = DEMO_USER["full_name"]

        if not user.profile:
            user.profile = UserProfile(user_id=user.id)
            db.add(user.profile)
            db.flush()

        user.profile.allergens = list(
            db.scalars(select(Allergen).where(Allergen.code.in_(DEMO_USER["allergen_codes"]))).all()
        )
        user.profile.dietary_preferences = list(
            db.scalars(select(DietaryPreference).where(DietaryPreference.code.in_(DEMO_USER["diet_codes"]))).all()
        )
        user.profile.notes = DEMO_USER["notes"]
        db.commit()


if __name__ == "__main__":
    upsert_allergens()
    upsert_dietary_preferences()
    upsert_demo_restaurants_and_dishes()
    upsert_demo_user()
    print("Seed completed. Demo user: demo@example.com")
