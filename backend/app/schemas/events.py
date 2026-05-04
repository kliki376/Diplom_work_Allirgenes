from typing import Any, Optional

from pydantic import BaseModel, Field


class ProductEventRequest(BaseModel):
    event_name: str = Field(..., min_length=1, max_length=100)
    user_id: Optional[int] = None
    payload: dict[str, Any] = Field(default_factory=dict)


class ProductEventResponse(BaseModel):
    id: int
    event_name: str


class ApiMetricsSummary(BaseModel):
    total_requests: int
    success_rate: float
    avg_duration_ms: float
    p95_duration_ms: float
