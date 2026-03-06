from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import DishResult, RecommendationsResponse
from ..services import get_recommendations

router = APIRouter(prefix="/api/recommendations", tags=["Recommendations"])


@router.get("", response_model=RecommendationsResponse)
def recommendations(
    user_id: int = Query(..., ge=1),
    q: str = Query(default="", max_length=500),
    limit: int = Query(default=10, ge=1, le=50),
    db: Session = Depends(get_db),
) -> RecommendationsResponse:
    dishes = get_recommendations(db=db, user_id=user_id, query_text=q, limit=limit)

    items = [
        DishResult(
            dish_id=dish.id,
            dish_name=dish.name,
            restaurant_name=dish.restaurant.name if dish.restaurant else "Unknown",
            description=dish.description,
            allergen_codes=sorted([a.code for a in dish.allergens]),
            relevance_score=1.0,
            explanation_hint="Персональная рекомендация с учётом профиля",
        )
        for dish in dishes
    ]
    return RecommendationsResponse(user_id=user_id, total=len(items), items=items)
