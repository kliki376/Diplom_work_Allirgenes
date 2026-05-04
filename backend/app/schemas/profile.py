from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict, Field


class UserCreate(BaseModel):
    email: str
    full_name: Optional[str] = None
    external_id: Optional[str] = None


class UserOut(BaseModel):
    id: int
    email: str
    full_name: Optional[str]
    external_id: Optional[str]

    model_config = ConfigDict(from_attributes=True)


class ProfileUpsertRequest(BaseModel):
    allergen_codes: List[str] = Field(default_factory=list)
    dietary_preference_codes: List[str] = Field(default_factory=list)
    notes: Optional[str] = None


class ProfileWebhookRequest(BaseModel):
    email: str
    external_id: Optional[str] = None
    full_name: Optional[str] = None
    allergen_codes: List[str] = Field(default_factory=list)
    dietary_preference_codes: List[str] = Field(default_factory=list)
    notes: Optional[str] = None


class OrderWebhookRequest(BaseModel):
    email: Optional[str] = None
    external_id: Optional[str] = None
    dish_id: Optional[int] = None
    dish_name: Optional[str] = None
    restaurant_name: Optional[str] = None
    quantity: int = Field(default=1, ge=1, le=99)
    comment: Optional[str] = None


class OrderWebhookResponse(BaseModel):
    event_id: int
    event_name: str
    status: str
    user_id: Optional[int] = None


class ProfileResponse(BaseModel):
    user_id: int
    email: str
    full_name: Optional[str] = None
    external_id: Optional[str] = None
    allergen_codes: List[str] = Field(default_factory=list)
    dietary_preference_codes: List[str] = Field(default_factory=list)
    notes: Optional[str] = None
    updated_at: Optional[datetime] = None
