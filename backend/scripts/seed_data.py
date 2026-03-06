from sqlalchemy import select

from app.database import SessionLocal
from app.models import Allergen, DietaryPreference, Dish, Restaurant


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


def upsert_demo_restaurant_and_dishes() -> None:
    with SessionLocal() as db:
        restaurant = db.scalar(select(Restaurant).where(Restaurant.name == "Demo Kitchen"))
        if not restaurant:
            restaurant = Restaurant(name="Demo Kitchen", vendor_type="restaurant")
            db.add(restaurant)
            db.flush()

        demo_dishes = [
            ("Tomato Soup", "Tomato, basil, olive oil"),
            ("Peanut Noodles", "Noodles, peanut sauce, soy sauce"),
            ("Grilled Salmon", "Salmon, lemon, herbs"),
        ]
        for name, description in demo_dishes:
            exists = db.scalar(select(Dish).where(Dish.restaurant_id == restaurant.id, Dish.name == name))
            if not exists:
                db.add(Dish(restaurant_id=restaurant.id, name=name, description=description, is_active=True))
        db.commit()


if __name__ == "__main__":
    upsert_allergens()
    upsert_dietary_preferences()
    upsert_demo_restaurant_and_dishes()
    print("Seed completed.")
