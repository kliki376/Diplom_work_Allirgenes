from typing import List, Optional

from pydantic import BaseModel, Field


class CatalogDish(BaseModel):
    id: int
    restaurant_id: int
    name: str
    description: Optional[str] = None
    allergen_codes: List[str] = Field(default_factory=list)
    matched_allergen_codes: List[str] = Field(default_factory=list)
    is_safe_for_profile: Optional[bool] = None
    allergen_confidence: Optional[float] = None


class CatalogRestaurant(BaseModel):
    id: int
    name: str
    vendor_type: str
    cuisine: str
    rating: float
    delivery_time: str
    delivery_price: str
    dish_count: int
    safe_dish_count: Optional[int] = None
    allergen_codes: List[str] = Field(default_factory=list)


class RestaurantListResponse(BaseModel):
    total: int
    items: List[CatalogRestaurant]


class RestaurantMenuResponse(BaseModel):
    restaurant: CatalogRestaurant
    total: int
    items: List[CatalogDish]
