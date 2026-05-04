from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ..database import get_db
from ..models import Allergen, DietaryPreference, SearchHistory, User, UserProfile
from ..schemas import (
    ProfileResponse,
    ProfileUpsertRequest,
    SearchHistoryItem,
    SearchHistoryResponse,
    UserCreate,
    UserOut,
)
from ..services import track_event

router = APIRouter(prefix="/api/profile", tags=["Profile"])


def _build_profile_response(user: User) -> ProfileResponse:
    profile = user.profile
    return ProfileResponse(
        user_id=user.id,
        email=user.email,
        full_name=user.full_name,
        external_id=user.external_id,
        allergen_codes=sorted([a.code for a in profile.allergens]) if profile else [],
        dietary_preference_codes=sorted([d.code for d in profile.dietary_preferences]) if profile else [],
        notes=profile.notes if profile else None,
        updated_at=profile.updated_at if profile else None,
    )


def _get_allergens(db: Session, codes: List[str]) -> List[Allergen]:
    if not codes:
        return []
    rows = list(db.scalars(select(Allergen).where(Allergen.code.in_(codes))).all())
    found_codes = {row.code for row in rows}
    missing = sorted(set(codes) - found_codes)
    if missing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unknown allergen codes: {', '.join(missing)}",
        )
    return rows


def _get_dietary_preferences(db: Session, codes: List[str]) -> List[DietaryPreference]:
    if not codes:
        return []
    rows = list(db.scalars(select(DietaryPreference).where(DietaryPreference.code.in_(codes))).all())
    found_codes = {row.code for row in rows}
    missing = sorted(set(codes) - found_codes)
    if missing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unknown dietary preference codes: {', '.join(missing)}",
        )
    return rows


@router.post("/users", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)) -> User:
    exists = db.scalar(select(User).where(User.email == payload.email))
    if exists:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User with this email already exists")

    user = User(email=payload.email, full_name=payload.full_name, external_id=payload.external_id)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.get("/lookup/by-identity", response_model=ProfileResponse)
def lookup_profile(
    email: str | None = Query(default=None),
    external_id: str | None = Query(default=None),
    db: Session = Depends(get_db),
) -> ProfileResponse:
    if not email and not external_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="email or external_id is required")

    condition = User.external_id == external_id if external_id else User.email == email
    user = db.scalar(
        select(User)
        .options(
            selectinload(User.profile).selectinload(UserProfile.allergens),
            selectinload(User.profile).selectinload(UserProfile.dietary_preferences),
        )
        .where(condition)
    )
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    return _build_profile_response(user)


@router.get("/{user_id}", response_model=ProfileResponse)
def get_profile(user_id: int, db: Session = Depends(get_db)) -> ProfileResponse:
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

    return _build_profile_response(user)


@router.get("/{user_id}/history", response_model=SearchHistoryResponse)
def get_search_history(
    user_id: int,
    limit: int = Query(default=10, ge=1, le=50),
    db: Session = Depends(get_db),
) -> SearchHistoryResponse:
    user_exists = db.scalar(select(User.id).where(User.id == user_id))
    if not user_exists:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    history = list(
        db.scalars(
            select(SearchHistory)
            .where(SearchHistory.user_id == user_id)
            .order_by(SearchHistory.created_at.desc())
            .limit(limit)
        ).all()
    )
    items = [
        SearchHistoryItem(
            id=item.id,
            query_text=item.query_text,
            result_count=item.result_count,
            created_at=item.created_at,
        )
        for item in history
    ]
    return SearchHistoryResponse(user_id=user_id, total=len(items), items=items)


@router.put("/{user_id}", response_model=ProfileResponse)
def upsert_profile(user_id: int, payload: ProfileUpsertRequest, db: Session = Depends(get_db)) -> ProfileResponse:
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

    profile = user.profile
    if not profile:
        profile = UserProfile(user_id=user.id)
        db.add(profile)
        db.flush()
        user.profile = profile

    profile.allergens = _get_allergens(db, payload.allergen_codes)
    profile.dietary_preferences = _get_dietary_preferences(db, payload.dietary_preference_codes)
    profile.notes = payload.notes
    track_event(
        db,
        event_name="profile_saved",
        user_id=user.id,
        payload={
            "allergen_codes": payload.allergen_codes,
            "dietary_preference_codes": payload.dietary_preference_codes,
        },
    )

    db.commit()
    db.refresh(user)
    return _build_profile_response(user)
