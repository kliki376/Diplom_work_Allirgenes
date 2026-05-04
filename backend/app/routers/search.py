from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ..database import get_db
from ..models import SearchHistory, User, UserProfile
from ..schemas import DishResult, SearchResponse
from ..services import get_agent_hub, search_dishes, track_event

router = APIRouter(prefix="/api/search", tags=["Search"])


def _profile_summary(user: User) -> str:
    if not user.profile:
        return "profile is empty"

    allergens = ", ".join(sorted(allergen.code for allergen in user.profile.allergens)) or "none"
    diets = ", ".join(sorted(diet.code for diet in user.profile.dietary_preferences)) or "none"
    return f"allergens: {allergens}; dietary preferences: {diets}; notes: {user.profile.notes or ''}"


def _rewrite_query_safely(query: str, user: User) -> str:
    try:
        rewritten = get_agent_hub().rewrite_query(query=query, profile_summary=_profile_summary(user))
    except Exception:
        return query
    return rewritten or query


def _explain_dish_safely(query: str, dish_name: str, allergen_codes: list[str]) -> str:
    reason = "The dish passed strict filtering against the user's profile allergens."
    if allergen_codes:
        reason += f" Marked allergens: {', '.join(allergen_codes)}."
    else:
        reason += " No explicit allergens are marked; sensitive users should confirm the ingredient list."

    try:
        explanation = get_agent_hub().explain_recommendation(
            query=query,
            dish_name=dish_name,
            safe=True,
            reason=reason,
        )
    except Exception:
        return reason
    return explanation or reason


def _response_warnings(user: User, total: int) -> tuple[list[str], list[str]]:
    warnings: list[str] = []
    suggestions: list[str] = []

    profile_is_empty = not user.profile or (
        not user.profile.allergens and not user.profile.dietary_preferences and not user.profile.notes
    )
    if profile_is_empty:
        warnings.append("PROFILE_INCOMPLETE")
        suggestions.append("Complete the allergy and diet profile before relying on recommendations.")

    if total == 0:
        warnings.append("NO_SAFE_MATCHES")
        suggestions.extend(
            [
                "Try a broader query, for example soup, salad, chicken, or dessert.",
                "Check whether the profile excludes all matching dishes.",
            ]
        )

    return warnings, suggestions


def _dish_safety_warnings(description: str | None, confidence: float | None) -> list[str]:
    warnings: list[str] = []
    if not description:
        warnings.append("INGREDIENTS_UNAVAILABLE")
    if confidence is None:
        warnings.append("ALLERGEN_MARKUP_UNVERIFIED")
    elif confidence < 0.7:
        warnings.append("LOW_ALLERGEN_CONFIDENCE")
    return warnings


@router.get("", response_model=SearchResponse)
def semantic_search(
    user_id: int = Query(..., ge=1),
    q: str = Query(..., min_length=1, max_length=500),
    limit: int = Query(default=10, ge=1, le=50),
    db: Session = Depends(get_db),
) -> SearchResponse:
    user = db.scalar(
        select(User)
        .options(
            selectinload(User.profile).selectinload(UserProfile.allergens),
            selectinload(User.profile).selectinload(UserProfile.dietary_preferences),
        )
        .where(User.id == user_id)
    )
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    normalized_query = _rewrite_query_safely(q, user)
    excluded_allergen_ids = [allergen.id for allergen in user.profile.allergens] if user.profile else []
    dishes = search_dishes(
        db=db,
        query_text=normalized_query,
        excluded_allergen_ids=excluded_allergen_ids,
        limit=limit,
    )

    db.add(SearchHistory(user_id=user.id, query_text=q, result_count=len(dishes)))
    track_event(
        db,
        event_name="search_executed",
        user_id=user.id,
        payload={
            "query": q,
            "normalized_query": normalized_query,
            "result_count": len(dishes),
        },
    )
    db.commit()

    items = []
    for dish in dishes:
        allergen_codes = sorted([a.code for a in dish.allergens])
        explanation_hint = _explain_dish_safely(normalized_query, dish.name, allergen_codes)
        track_event(
            db,
            event_name="explanation_generated",
            user_id=user.id,
            payload={"dish_id": dish.id, "source": "search"},
        )
        items.append(
            DishResult(
                dish_id=dish.id,
                dish_name=dish.name,
                restaurant_name=dish.restaurant.name if dish.restaurant else "Unknown",
                description=dish.description,
                allergen_codes=allergen_codes,
                relevance_score=1.0,
                explanation_hint=explanation_hint,
                safety_warnings=_dish_safety_warnings(dish.description, dish.allergen_confidence),
            )
        )
    if items:
        db.commit()

    warnings, suggestions = _response_warnings(user, len(items))
    return SearchResponse(
        user_id=user.id,
        query=q,
        normalized_query=normalized_query,
        total=len(items),
        items=items,
        warnings=warnings,
        suggestions=suggestions,
    )
