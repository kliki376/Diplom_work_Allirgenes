from typing import List

from ..config import get_settings
from .openai_client import get_openai_client


def get_text_embedding(text: str) -> List[float]:
    settings = get_settings()
    client = get_openai_client()
    response = client.embeddings.create(
        model=settings.openai_embedding_model,
        input=text,
    )
    return response.data[0].embedding
