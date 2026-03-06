from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ..database import get_db
from ..models import SearchHistory, User, UserProfile
from ..schemas import DishResult, SearchResponse
from ..services import search_dishes

router = APIRouter(prefix="/api/search", tags=["Search"])


@router.get("", response_model=SearchResponse)
def semantic_search(
    user_id: int = Query(..., ge=1),
    q: str = Query(..., min_length=1, max_length=500),
    limit: int = Query(default=10, ge=1, le=50),
    db: Session = Depends(get_db),
) -> SearchResponse:
    user = db.scalar(
        select(User)
        .options(selectinload(User.profile).selectinload(UserProfile.allergens))
        .where(User.id == user_id)
    )
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    excluded_allergen_ids = [allergen.id for allergen in user.profile.allergens] if user.profile else []
    dishes = search_dishes(
        db=db,
        query_text=q,
        excluded_allergen_ids=excluded_allergen_ids,
        limit=limit,
    )

    db.add(SearchHistory(user_id=user.id, query_text=q, result_count=len(dishes)))
    db.commit()

    items = [
        DishResult(
            dish_id=dish.id,
            dish_name=dish.name,
            restaurant_name=dish.restaurant.name if dish.restaurant else "Unknown",
            description=dish.description,
            allergen_codes=sorted([a.code for a in dish.allergens]),
            relevance_score=1.0,
            explanation_hint="Совпадение по запросу и фильтрам профиля",
        )
        for dish in dishes
    ]

    return SearchResponse(user_id=user.id, query=q, total=len(items), items=items)
