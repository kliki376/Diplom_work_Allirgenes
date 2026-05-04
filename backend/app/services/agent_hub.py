from __future__ import annotations

from functools import lru_cache
from typing import List

from sqlalchemy.orm import Session

from ..config import get_settings
from .knowledge_base import list_knowledge_items
from .openai_client import get_openai_client


class AgentHub:
    """
    3 roles in one hub:
    1) onboarding_agent - profile questions
    2) query_agent - search query normalization
    3) explainer_agent - recommendation explanation
    """

    def __init__(self) -> None:
        self.settings = get_settings()

    @lru_cache(maxsize=256)
    def _run_text_task(self, system_prompt: str, user_prompt: str) -> str:
        # MVP: agent layer works directly via OpenAI API.
        client = get_openai_client()
        response = client.chat.completions.create(
            model=self.settings.openai_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.2,
        )
        return (response.choices[0].message.content or "").strip()

    def onboarding_questions(self, db: Session, locale: str = "ru") -> List[str]:
        kb = list_knowledge_items(db, scope="onboarding_question")
        if kb:
            return [item.content for item in kb]

        if locale == "ru":
            return [
                "Есть ли у вас аллергия на арахис, молоко, яйца, рыбу, глютен или другие аллергены?",
                "Какой формат питания вам ближе: vegan, vegetarian, keto, halal?",
                "Какие ингредиенты вам нежелательны или запрещены?",
            ]
        return [
            "Do you have allergies to peanuts, milk, eggs, fish, gluten, or others?",
            "Which diet type do you follow: vegan, vegetarian, keto, halal?",
            "Which ingredients should be avoided for you?",
        ]

    def rewrite_query(self, query: str, profile_summary: str = "") -> str:
        system_prompt = (
            "You are a food search assistant. Rewrite query to concise search intent in Russian. "
            "Do not add ingredients that user did not mention."
        )
        user_prompt = f"query={query}\nprofile={profile_summary}"
        return self._run_text_task(system_prompt, user_prompt)

    def explain_recommendation(self, query: str, dish_name: str, safe: bool, reason: str = "") -> str:
        system_prompt = (
            "Ты помощник по подбору еды с учетом аллергенов. Дай короткое объяснение на русском "
            "(1-2 предложения), почему блюдо включено или исключено. Не обещай абсолютную безопасность: "
            "пиши, что вывод основан на доступном составе и профиле пользователя. Если данных мало, "
            "скажи, что состав нужно уточнить у ресторана."
        )
        user_prompt = f"Запрос: {query}\nБлюдо: {dish_name}\nБезопасно: {safe}\nПричина: {reason}"
        return self._run_text_task(system_prompt, user_prompt)


@lru_cache()
def get_agent_hub() -> AgentHub:
    return AgentHub()
