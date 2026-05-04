from typing import Any, Optional

from sqlalchemy.orm import Session

from ..models import ProductEvent


def track_event(
    db: Session,
    event_name: str,
    user_id: Optional[int] = None,
    payload: Optional[dict[str, Any]] = None,
) -> ProductEvent:
    event = ProductEvent(
        event_name=event_name,
        user_id=user_id,
        payload_json=payload or {},
    )
    db.add(event)
    return event
