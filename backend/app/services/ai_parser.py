import json
from typing import Iterable, List

from ..config import get_settings
from ..models import Allergen
from .openai_client import get_openai_client


ALLERGEN_ALIASES = {
    "celery": ["celery"],
    "cereals_gluten": ["cereals_gluten", "gluten", "wheat", "barley", "rye", "oats"],
    "crustaceans": ["crustaceans", "crustacean", "shrimp", "prawn", "crab", "lobster"],
    "eggs": ["eggs", "egg"],
    "fish": ["fish", "salmon", "tuna", "cod"],
    "lupin": ["lupin"],
    "milk": ["milk", "dairy", "cheese", "cream", "butter", "yogurt"],
    "molluscs": ["molluscs", "mollusc", "mussels", "oyster", "clam", "squid"],
    "mustard": ["mustard"],
    "peanuts": ["peanuts", "peanut"],
    "sesame": ["sesame"],
    "soybeans": ["soybeans", "soybean", "soy", "soya"],
    "sulphites": ["sulphites", "sulphite", "sulfites", "sulfite"],
    "tree_nuts": ["tree_nuts", "tree nuts", "almond", "hazelnut", "walnut", "cashew", "pistachio"],
}


def parse_dish_allergens(description: str, reference_allergens: Iterable[Allergen]) -> List[str]:
    reference = list(reference_allergens)
    if not description:
        return []

    llm_codes = _parse_dish_allergens_with_llm(description=description, reference_allergens=reference)
    if llm_codes is not None:
        return llm_codes

    return _parse_dish_allergens_with_rules(description=description, reference_allergens=reference)


def _parse_dish_allergens_with_rules(description: str, reference_allergens: Iterable[Allergen]) -> List[str]:
    normalized = (description or "").lower()
    detected = []
    for allergen in reference_allergens:
        code = allergen.code.lower()
        name = allergen.name.lower()
        aliases = ALLERGEN_ALIASES.get(code, [])
        if code in normalized or name in normalized or any(alias in normalized for alias in aliases):
            detected.append(allergen.code)
    return sorted(set(detected))


def _parse_dish_allergens_with_llm(description: str, reference_allergens: list[Allergen]) -> List[str] | None:
    settings = get_settings()
    if not settings.openai_api_key:
        return None

    allowed_codes = {allergen.code for allergen in reference_allergens}
    reference_text = "\n".join(f"- {allergen.code}: {allergen.name}" for allergen in reference_allergens)
    prompt = (
        "Определи аллергены из описания блюда. Используй только коды из справочника. "
        "Верни строго JSON-массив строк без пояснений, например [\"milk\", \"peanuts\"]. "
        "Если аллергенов нет или данных недостаточно, верни [].\n\n"
        f"Справочник:\n{reference_text}\n\n"
        f"Описание блюда:\n{description}"
    )

    try:
        client = get_openai_client()
        response = client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                {
                    "role": "system",
                    "content": "Ты эксперт по пищевым аллергенам. Отвечай только валидным JSON.",
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0,
        )
        raw = (response.choices[0].message.content or "").strip()
        detected = json.loads(raw)
    except Exception:
        return None

    if not isinstance(detected, list):
        return None

    return sorted({str(code).strip() for code in detected if str(code).strip() in allowed_codes})
