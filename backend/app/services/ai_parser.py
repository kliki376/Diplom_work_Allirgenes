from typing import Iterable, List

from ..models import Allergen


def parse_dish_allergens(description: str, reference_allergens: Iterable[Allergen]) -> List[str]:
    """
    MVP heuristic parser.
    На раннем этапе используем простое совпадение по названию/коду,
    затем заменим на structured output через GPT-4o-mini.
    """
    normalized = (description or "").lower()
    detected = []
    for allergen in reference_allergens:
        code = allergen.code.lower()
        name = allergen.name.lower()
        if code in normalized or name in normalized:
            detected.append(allergen.code)
    return sorted(set(detected))
