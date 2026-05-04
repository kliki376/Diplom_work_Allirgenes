from ..config import get_settings
from .openai_client import get_openai_client


def generate_recommendation_explanation(query: str, dish_name: str, is_safe: bool) -> str:
    settings = get_settings()
    client = get_openai_client()

    safety_note = "подходит по доступному составу и профилю" if is_safe else "может не подходить профилю"
    prompt = (
        "Сформулируй короткое объяснение на русском (1-2 предложения), почему блюдо рекомендовано "
        "или исключено. Не обещай абсолютную безопасность: вывод основан только на доступном составе "
        "и профиле пользователя. Если данных недостаточно, посоветуй уточнить состав у ресторана."
        f"\nЗапрос пользователя: {query}"
        f"\nБлюдо: {dish_name}"
        f"\nСтатус: {safety_note}"
    )

    response = client.chat.completions.create(
        model=settings.openai_model,
        messages=[
            {"role": "system", "content": "Ты помощник по персонализированному подбору блюд."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )
    return (response.choices[0].message.content or "").strip()
