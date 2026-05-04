from __future__ import annotations

import os

import chainlit as cl
import httpx

from backend_client import BackendClient


DEFAULT_USER_ID = os.getenv("CHAINLIT_DEFAULT_USER_ID")
client = BackendClient()


def _parse_user_id(text: str) -> int | None:
    value = text.strip()
    if value.startswith("/user"):
        value = value.replace("/user", "", 1).strip()
    if value.isdigit():
        return int(value)
    return None


def _parse_email_command(text: str) -> str | None:
    value = text.strip()
    if not value.startswith("/email"):
        return None
    email = value.replace("/email", "", 1).strip()
    return email or None


def _format_dishes(payload: dict) -> str:
    items = payload.get("items", [])
    if not items:
        return (
            "Подходящих блюд не найдено. Попробуйте расширить запрос или временно снять часть "
            "необязательных ограничений в профиле."
        )

    lines = []
    for index, item in enumerate(items, start=1):
        allergens = ", ".join(item.get("allergen_codes") or []) or "нет отмеченных аллергенов"
        explanation = item.get("explanation_hint") or "Объяснение недоступно."
        description = item.get("description") or "Состав не указан."
        lines.append(
            "\n".join(
                [
                    f"**{index}. {item['dish_name']}**",
                    f"Ресторан: {item['restaurant_name']}",
                    f"Состав: {description}",
                    f"Аллергены: `{allergens}`",
                    f"Почему показано: {explanation}",
                ]
            )
        )
    return "\n\n---\n\n".join(lines)


def _format_history(payload: dict) -> str:
    items = payload.get("items", [])
    if not items:
        return "История поиска пока пустая."
    return "\n".join(
        f"- `{item['query_text']}` - {item['result_count']} результатов" for item in items
    )


async def _send_backend_error(error: Exception) -> None:
    if isinstance(error, httpx.HTTPStatusError):
        await cl.Message(content=f"Backend вернул ошибку: `{error.response.text}`").send()
        return
    await cl.Message(content=f"Не получилось связаться с backend: `{error}`").send()


@cl.on_chat_start
async def on_chat_start() -> None:
    if DEFAULT_USER_ID and DEFAULT_USER_ID.isdigit():
        cl.user_session.set("user_id", int(DEFAULT_USER_ID))
        await cl.Message(
            content=(
                f"Профиль пользователя подключен: `{DEFAULT_USER_ID}`.\n\n"
                "Напишите, что хотите найти, или используйте `/recommend` для персональных рекомендаций."
            )
        ).send()
        return

    await cl.Message(
        content=(
            "Введите `user_id` из backend-профиля, например `1` или `/user 1`.\n"
            "Если знаете только email из Tilda Members, используйте `/email demo@example.com`.\n\n"
            "После этого можно писать запросы вроде: `легкий суп без арахиса`."
        )
    ).send()


@cl.on_message
async def on_message(message: cl.Message) -> None:
    text = message.content.strip()
    user_id = cl.user_session.get("user_id")
    parsed_user_id = _parse_user_id(text)
    parsed_email = _parse_email_command(text)

    if parsed_user_id:
        cl.user_session.set("user_id", parsed_user_id)
        await cl.Message(content=f"Готово, работаю с профилем пользователя `{parsed_user_id}`.").send()
        return

    if parsed_email:
        try:
            profile = await client.lookup_profile(email=parsed_email)
        except Exception as error:
            await _send_backend_error(error)
            return
        cl.user_session.set("user_id", profile["user_id"])
        await cl.Message(
            content=f"Нашел профиль `{parsed_email}`. Работаю с user_id `{profile['user_id']}`."
        ).send()
        return

    if not user_id:
        await cl.Message(content="Сначала укажите `user_id` (`/user 1`) или email (`/email demo@example.com`).").send()
        return

    try:
        if text == "/history":
            payload = await client.history(user_id=user_id)
            await cl.Message(content=_format_history(payload)).send()
            return

        if text.startswith("/recommend"):
            query = text.replace("/recommend", "", 1).strip()
            payload = await client.recommendations(user_id=user_id, query=query)
            await cl.Message(content=_format_dishes(payload)).send()
            return

        payload = await client.search(user_id=user_id, query=text)
        await cl.Message(content=_format_dishes(payload)).send()
    except Exception as error:
        await _send_backend_error(error)
