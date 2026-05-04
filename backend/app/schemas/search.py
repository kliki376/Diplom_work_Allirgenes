from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field


class DishResult(BaseModel):
    dish_id: int
    dish_name: str
    restaurant_name: str
    description: Optional[str] = None
    allergen_codes: List[str] = Field(default_factory=list)
    relevance_score: float = 0.0
    explanation_hint: Optional[str] = None
    safety_warnings: List[str] = Field(default_factory=list)


class SearchResponse(BaseModel):
    user_id: int
    query: str
    normalized_query: Optional[str] = None
    total: int
    items: List[DishResult]
    warnings: List[str] = Field(default_factory=list)
    suggestions: List[str] = Field(default_factory=list)


class SearchHistoryItem(BaseModel):
    id: int
    query_text: str
    result_count: int
    created_at: datetime


class SearchHistoryResponse(BaseModel):
    user_id: int
    total: int
    items: List[SearchHistoryItem]


class RecommendationsResponse(BaseModel):
    user_id: int
    total: int
    items: List[DishResult]
    warnings: List[str] = Field(default_factory=list)
    suggestions: List[str] = Field(default_factory=list)
