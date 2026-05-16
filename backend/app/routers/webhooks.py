from typing import Any

from fastapi import APIRouter, Depends, Header, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from ..config import get_settings
from ..database import get_db
from ..models import User, UserProfile
from ..routers.profile import _get_allergens, _get_dietary_preferences
from ..schemas import OrderWebhookRequest, OrderWebhookResponse, ProfileResponse, ProfileWebhookRequest
from ..services import track_event

router = APIRouter(prefix="/api/webhooks", tags=["Webhooks"])


def _validate_tilda_secret(x_tilda_secret: str | None) -> None:
    expected = get_settings().tilda_webhook_secret
    if not expected:
        return
    if x_tilda_secret != expected:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid legacy webhook secret")


def _split_codes(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        raw_items = value
    else:
        raw_items = str(value).replace(";", ",").split(",")
    return sorted({str(item).strip() for item in raw_items if str(item).strip()})


async def _read_profile_payload(request: Request) -> ProfileWebhookRequest:
    content_type = request.headers.get("content-type", "")
    if "application/json" in content_type:
        data = await request.json()
    else:
        form = await request.form()
        data = dict(form)

    email = data.get("email") or data.get("Email") or data.get("member_email")
    if not email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="email is required")

    return ProfileWebhookRequest(
        email=str(email),
        external_id=data.get("external_id") or data.get("tilda_member_id") or data.get("member_id"),
        full_name=data.get("full_name") or data.get("name") or data.get("Name"),
        allergen_codes=_split_codes(data.get("allergen_codes") or data.get("allergens")),
        dietary_preference_codes=_split_codes(data.get("dietary_preference_codes") or data.get("diets")),
        notes=data.get("notes") or data.get("comment") or data.get("Comment"),
    )


async def _read_order_payload(request: Request) -> OrderWebhookRequest:
    content_type = request.headers.get("content-type", "")
    if "application/json" in content_type:
        data = await request.json()
    else:
        form = await request.form()
        data = dict(form)

    quantity = data.get("quantity") or data.get("qty") or 1
    try:
        parsed_quantity = int(quantity)
    except (TypeError, ValueError):
        parsed_quantity = 1

    dish_id = data.get("dish_id")
    try:
        parsed_dish_id = int(dish_id) if dish_id not in (None, "") else None
    except (TypeError, ValueError):
        parsed_dish_id = None

    return OrderWebhookRequest(
        email=data.get("email") or data.get("Email") or data.get("member_email"),
        external_id=data.get("external_id") or data.get("tilda_member_id") or data.get("member_id"),
        dish_id=parsed_dish_id,
        dish_name=data.get("dish_name") or data.get("Dish") or data.get("product"),
        restaurant_name=data.get("restaurant_name") or data.get("Restaurant"),
        quantity=parsed_quantity,
        comment=data.get("comment") or data.get("Comment") or data.get("notes"),
    )


def _find_user_for_webhook(db: Session, email: str | None, external_id: str | None) -> User | None:
    if external_id:
        user = db.scalar(select(User).where(User.external_id == external_id))
        if user:
            return user
    if email:
        return db.scalar(select(User).where(User.email == email))
    return None


@router.post("/tilda/profile", response_model=ProfileResponse)
async def upsert_profile_from_tilda(
    request: Request,
    x_tilda_secret: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> ProfileResponse:
    _validate_tilda_secret(x_tilda_secret)
    payload = await _read_profile_payload(request)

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
    track_event(
        db,
        event_name="profile_saved",
        user_id=user.id,
        payload={
            "source": "tilda_webhook",
            "allergen_codes": payload.allergen_codes,
            "dietary_preference_codes": payload.dietary_preference_codes,
        },
    )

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


@router.post("/tilda/order", response_model=OrderWebhookResponse, status_code=status.HTTP_201_CREATED)
async def create_mock_order_from_tilda(
    request: Request,
    x_tilda_secret: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> OrderWebhookResponse:
    _validate_tilda_secret(x_tilda_secret)
    payload = await _read_order_payload(request)
    user = _find_user_for_webhook(db, payload.email, payload.external_id)

    event = track_event(
        db,
        event_name="mock_order_created",
        user_id=user.id if user else None,
        payload={
            "source": "tilda_webhook",
            "email": payload.email,
            "external_id": payload.external_id,
            "dish_id": payload.dish_id,
            "dish_name": payload.dish_name,
            "restaurant_name": payload.restaurant_name,
            "quantity": payload.quantity,
            "comment": payload.comment,
        },
    )
    db.commit()
    db.refresh(event)

    return OrderWebhookResponse(
        event_id=event.id,
        event_name=event.event_name,
        status="mock_received",
        user_id=event.user_id,
    )
