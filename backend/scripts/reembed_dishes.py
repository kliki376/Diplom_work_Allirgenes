import argparse

from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.database import SessionLocal
from app.models import Dish
from app.services.embeddings import update_dish_embedding


def reembed_dishes(only_missing: bool = True, limit: int | None = None) -> int:
    with SessionLocal() as db:
        stmt = (
            select(Dish)
            .options(selectinload(Dish.restaurant), selectinload(Dish.allergens))
            .where(Dish.is_active.is_(True))
            .order_by(Dish.id)
        )
        if only_missing:
            stmt = stmt.where(Dish.embedding.is_(None))
        if limit:
            stmt = stmt.limit(limit)

        dishes = list(db.scalars(stmt).all())
        for dish in dishes:
            update_dish_embedding(dish)

        db.commit()
        return len(dishes)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate and store pgvector embeddings for active dishes.")
    parser.add_argument("--all", action="store_true", help="Rebuild embeddings for all active dishes.")
    parser.add_argument("--limit", type=int, default=None, help="Maximum number of dishes to process.")
    args = parser.parse_args()

    count = reembed_dishes(only_missing=not args.all, limit=args.limit)
    print(f"Updated embeddings for {count} dishes.")


if __name__ == "__main__":
    main()
