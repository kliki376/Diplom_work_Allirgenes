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


class SearchResponse(BaseModel):
    user_id: int
    query: str
    total: int
    items: List[DishResult]


class RecommendationsResponse(BaseModel):
    user_id: int
    total: int
    items: List[DishResult]
