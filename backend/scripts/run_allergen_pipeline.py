from sqlalchemy import select

from app.database import SessionLocal
from app.models import Allergen, Dish
from app.services.ai_parser import parse_dish_allergens


def run_pipeline() -> None:
    with SessionLocal() as db:
        allergens = list(db.scalars(select(Allergen)).all())
        dishes = list(db.scalars(select(Dish)).all())
        if not allergens or not dishes:
            print("No allergens or dishes found. Run seed first.")
            return

        for dish in dishes:
            detected_codes = parse_dish_allergens(dish.description or "", allergens)
            detected_allergens = [a for a in allergens if a.code in detected_codes]
            dish.allergens = detected_allergens
            dish.allergen_confidence = 0.5 if detected_codes else 0.0

        db.commit()
        print(f"Processed {len(dishes)} dishes.")


if __name__ == "__main__":
    run_pipeline()
