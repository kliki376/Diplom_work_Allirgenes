from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ..models import Dish, dish_allergens
from .embeddings import get_text_embedding


def search_dishes(
    db: Session,
    query_text: str,
    excluded_allergen_ids: Optional[List[int]] = None,
    limit: int = 10,
    query_embedding: Optional[List[float]] = None,
) -> List[Dish]:
    if query_text or query_embedding:
        vector_matches = _search_dishes_by_vector(
            db=db,
            query_text=query_text,
            excluded_allergen_ids=excluded_allergen_ids,
            limit=limit,
            query_embedding=query_embedding,
        )
        if vector_matches:
            return vector_matches

    return _search_dishes_by_text(
        db=db,
        query_text=query_text,
        excluded_allergen_ids=excluded_allergen_ids,
        limit=limit,
    )


def _base_dish_statement(excluded_allergen_ids: Optional[List[int]] = None):
    stmt = (
        select(Dish)
        .options(selectinload(Dish.restaurant), selectinload(Dish.allergens))
        .where(Dish.is_active.is_(True))
    )

    if excluded_allergen_ids:
        excluded_subquery = (
            select(dish_allergens.c.dish_id)
            .where(dish_allergens.c.allergen_id.in_(excluded_allergen_ids))
            .subquery()
        )
        stmt = stmt.where(~Dish.id.in_(select(excluded_subquery.c.dish_id)))

    return stmt


def _search_dishes_by_vector(
    db: Session,
    query_text: str,
    excluded_allergen_ids: Optional[List[int]] = None,
    limit: int = 10,
    query_embedding: Optional[List[float]] = None,
) -> List[Dish]:
    bind = db.get_bind()
    if bind and bind.dialect.name == "sqlite":
        return []

    if query_embedding is None:
        try:
            query_embedding = get_text_embedding(query_text.strip())
        except Exception:
            return []

    distance = Dish.embedding.cosine_distance(query_embedding)
    stmt = (
        _base_dish_statement(excluded_allergen_ids)
        .where(Dish.embedding.is_not(None))
        .order_by(distance)
        .limit(limit)
    )
    return list(db.scalars(stmt).all())


def _search_dishes_by_text(
    db: Session,
    query_text: str,
    excluded_allergen_ids: Optional[List[int]] = None,
    limit: int = 10,
) -> List[Dish]:
    stmt = _base_dish_statement(excluded_allergen_ids)

    if query_text:
        pattern = f"%{query_text.strip()}%"
        stmt = stmt.where((Dish.name.ilike(pattern)) | (Dish.description.ilike(pattern)))

    stmt = stmt.limit(limit)
    return list(db.scalars(stmt).all())
