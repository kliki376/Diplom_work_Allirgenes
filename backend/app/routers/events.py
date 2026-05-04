from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import ProductEvent
from ..schemas import ApiMetricsSummary, ProductEventRequest, ProductEventResponse
from ..services import track_event

router = APIRouter(prefix="/api/events", tags=["Events"])


def _percentile(values: list[float], percentile: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    index = min(len(ordered) - 1, max(0, int(round((len(ordered) - 1) * percentile))))
    return round(ordered[index], 2)


@router.get("/metrics/summary", response_model=ApiMetricsSummary)
def metrics_summary(limit: int = 500, db: Session = Depends(get_db)) -> ApiMetricsSummary:
    events = list(
        db.scalars(
            select(ProductEvent)
            .where(ProductEvent.event_name == "api_request_completed")
            .order_by(ProductEvent.created_at.desc())
            .limit(limit)
        ).all()
    )
    durations = [float(event.payload_json.get("duration_ms", 0.0)) for event in events]
    success_count = sum(1 for event in events if int(event.payload_json.get("status_code", 500)) < 500)
    total = len(events)

    return ApiMetricsSummary(
        total_requests=total,
        success_rate=round(success_count / total, 4) if total else 0.0,
        avg_duration_ms=round(sum(durations) / total, 2) if total else 0.0,
        p95_duration_ms=_percentile(durations, 0.95),
    )


@router.post("", response_model=ProductEventResponse, status_code=status.HTTP_201_CREATED)
def create_event(payload: ProductEventRequest, db: Session = Depends(get_db)) -> ProductEventResponse:
    event = track_event(
        db,
        event_name=payload.event_name,
        user_id=payload.user_id,
        payload=payload.payload,
    )
    db.commit()
    db.refresh(event)
    return ProductEventResponse(id=event.id, event_name=event.event_name)
