from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ..config import get_settings
from ..database import get_db
from ..models import User, UserProfile
from ..routers.profile import _get_allergens, _get_dietary_preferences
from ..schemas import ProfileResponse, ProfileWebhookRequest

router = APIRouter(prefix="/api/webhooks", tags=["Webhooks"])


def _validate_tilda_secret(x_tilda_secret: str | None) -> None:
    expected = get_settings().tilda_webhook_secret
    if not expected:
        return
    if x_tilda_secret != expected:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Tilda webhook secret")


@router.post("/tilda/profile", response_model=ProfileResponse)
def upsert_profile_from_tilda(
    payload: ProfileWebhookRequest,
    x_tilda_secret: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> ProfileResponse:
    _validate_tilda_secret(x_tilda_secret)

    user = db.scalar(
        select(User)
        .options(
            selectinload(User.profile).selectinload(UserProfile.allergens),
            selectinload(User.profile).selectinload(UserProfile.dietary_preferences),
        )
        .where((User.external_id == payload.external_id) if payload.external_id else (User.email == payload.email))
    )
    if not user:
        user = User(email=payload.email, full_name=payload.full_name, external_id=payload.external_id)
        db.add(user)
        db.flush()

    if not user.profile:
        user.profile = UserProfile(user_id=user.id)
        db.add(user.profile)
        db.flush()

    user.full_name = payload.full_name or user.full_name
    user.external_id = payload.external_id or user.external_id
    user.profile.notes = payload.notes
    user.profile.allergens = _get_allergens(db, payload.allergen_codes)
    user.profile.dietary_preferences = _get_dietary_preferences(db, payload.dietary_preference_codes)

    db.commit()
    db.refresh(user)

    return ProfileResponse(
        user_id=user.id,
        email=user.email,
        full_name=user.full_name,
        external_id=user.external_id,
        allergen_codes=sorted([a.code for a in user.profile.allergens]),
        dietary_preference_codes=sorted([d.code for d in user.profile.dietary_preferences]),
        notes=user.profile.notes,
        updated_at=user.profile.updated_at,
    )
