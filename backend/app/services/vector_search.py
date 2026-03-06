from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ..models import Dish, dish_allergens


def search_dishes(
    db: Session,
    query_text: str,
    excluded_allergen_ids: Optional[List[int]] = None,
    limit: int = 10,
) -> List[Dish]:
    stmt = (
        select(Dish)
        .options(selectinload(Dish.restaurant), selectinload(Dish.allergens))
        .where(Dish.is_active.is_(True))
    )

    if query_text:
        pattern = f"%{query_text.strip()}%"
        stmt = stmt.where((Dish.name.ilike(pattern)) | (Dish.description.ilike(pattern)))

    if excluded_allergen_ids:
        excluded_subquery = (
            select(dish_allergens.c.dish_id)
            .where(dish_allergens.c.allergen_id.in_(excluded_allergen_ids))
            .subquery()
        )
        stmt = stmt.where(~Dish.id.in_(select(excluded_subquery.c.dish_id)))

    stmt = stmt.limit(limit)
    return list(db.scalars(stmt).all())
