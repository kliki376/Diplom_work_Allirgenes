from typing import List, Optional

from ..config import get_settings
from ..models import Dish
from .openai_client import get_openai_client


def get_text_embedding(text: str) -> List[float]:
    settings = get_settings()
    client = get_openai_client()
    response = client.embeddings.create(
        model=settings.openai_embedding_model,
        input=text,
    )
    return response.data[0].embedding


def build_dish_embedding_text(dish: Dish) -> str:
    parts = [
        dish.name,
        dish.description or "",
        dish.restaurant.name if dish.restaurant else "",
        ", ".join(sorted(allergen.code for allergen in dish.allergens)),
    ]
    return "\n".join(part for part in parts if part.strip())


def update_dish_embedding(dish: Dish) -> Optional[List[float]]:
    text = build_dish_embedding_text(dish)
    if not text:
        return None

    embedding = get_text_embedding(text)
    dish.embedding = embedding
    return embedding
