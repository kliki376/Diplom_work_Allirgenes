from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ..models import Dish, User
from .vector_search import search_dishes


def get_recommendations(db: Session, user_id: int, query_text: str = "", limit: int = 10) -> List[Dish]:
    user = db.scalar(select(User).where(User.id == user_id))
    if not user:
        return []

    excluded_allergen_ids = []
    if user.profile:
        excluded_allergen_ids = [item.id for item in user.profile.allergens]

    if query_text:
        return search_dishes(
            db=db,
            query_text=query_text,
            excluded_allergen_ids=excluded_allergen_ids,
            limit=limit,
        )

    stmt = (
        select(Dish)
        .options(selectinload(Dish.restaurant), selectinload(Dish.allergens))
        .where(Dish.is_active.is_(True))
        .order_by(Dish.updated_at.desc())
        .limit(limit * 3)
    )
    candidates = list(db.scalars(stmt).all())

    if not excluded_allergen_ids:
        return candidates[:limit]

    safe = [
        dish for dish in candidates if all(allergen.id not in excluded_allergen_ids for allergen in dish.allergens)
    ]
    return safe[:limit]
