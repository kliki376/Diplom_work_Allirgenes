from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class OrderItemIn(BaseModel):
    dish_id: Optional[int] = None
    dish_name: str
    restaurant_name: Optional[str] = None
    quantity: int = Field(default=1, ge=1, le=99)
    unit_price: int = Field(default=0, ge=0)
    safety_label: Optional[str] = None
    is_risky: bool = False


class OrderCreateRequest(BaseModel):
    user_id: int = Field(..., ge=1)
    customer_name: str
    phone: str
    address: str
    entrance: Optional[str] = None
    floor: Optional[str] = None
    comment: Optional[str] = None
    payment_method: str
    risk_summary: Optional[str] = None
    items: List[OrderItemIn] = Field(default_factory=list, min_length=1)


class OrderItemOut(BaseModel):
    id: int
    dish_id: Optional[int] = None
    dish_name: str
    restaurant_name: Optional[str] = None
    quantity: int
    unit_price: int
    line_total: int
    safety_label: Optional[str] = None
    is_risky: bool


class OrderOut(BaseModel):
    id: int
    public_number: str
    user_id: int
    customer_name: str
    phone: str
    address: str
    entrance: Optional[str] = None
    floor: Optional[str] = None
    comment: Optional[str] = None
    payment_method: str
    total_amount: int
    risk_summary: Optional[str] = None
    status: str
    created_at: datetime
    items: List[OrderItemOut] = Field(default_factory=list)


class OrderListResponse(BaseModel):
    user_id: int
    total: int
    items: List[OrderOut]
