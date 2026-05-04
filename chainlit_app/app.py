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


def _format_warnings(payload: dict) -> str:
    warnings = payload.get("warnings") or []
    suggestions = payload.get("suggestions") or []
    if not warnings and not suggestions:
        return ""

    lines = []
    if warnings:
        lines.append("Safety notes: " + ", ".join(f"`{warning}`" for warning in warnings))
    if suggestions:
        lines.extend(f"- {suggestion}" for suggestion in suggestions)
    return "\n\n" + "\n".join(lines)


def _format_dishes(payload: dict) -> str:
    items = payload.get("items", [])
    if not items:
        return "No suitable dishes found." + _format_warnings(payload)

    lines = []
    for index, item in enumerate(items, start=1):
        allergens = ", ".join(item.get("allergen_codes") or []) or "no marked allergens"
        explanation = item.get("explanation_hint") or "Explanation is unavailable."
        description = item.get("description") or "Ingredient list is unavailable."
        warnings = item.get("safety_warnings") or []
        warning_line = ""
        if warnings:
            warning_line = "\nSafety flags: " + ", ".join(f"`{warning}`" for warning in warnings)
        lines.append(
            "\n".join(
                [
                    f"**{index}. {item['dish_name']}**",
                    f"Restaurant: {item['restaurant_name']}",
                    f"Ingredients: {description}",
                    f"Allergens: `{allergens}`",
                    f"Why shown: {explanation}{warning_line}",
                ]
            )
        )
    return "\n\n---\n\n".join(lines) + _format_warnings(payload)


def _format_history(payload: dict) -> str:
    items = payload.get("items", [])
    if not items:
        return "Search history is empty."
    return "\n".join(f"- `{item['query_text']}` - {item['result_count']} results" for item in items)


async def _send_backend_error(error: Exception) -> None:
    if isinstance(error, httpx.HTTPStatusError):
        await cl.Message(content=f"Backend returned an error: `{error.response.text}`").send()
        return
    await cl.Message(content=f"Could not reach backend: `{error}`").send()


@cl.on_chat_start
async def on_chat_start() -> None:
    if DEFAULT_USER_ID and DEFAULT_USER_ID.isdigit():
        cl.user_session.set("user_id", int(DEFAULT_USER_ID))
        await cl.Message(
            content=(
                f"User profile connected: `{DEFAULT_USER_ID}`.\n\n"
                "Tell me what you want to find, or use `/recommend` for personalized recommendations."
            )
        ).send()
        return

    await cl.Message(
        content=(
            "Enter a backend `user_id`, for example `1` or `/user 1`.\n"
            "If you only know the Tilda Members email, use `/email demo@example.com`.\n\n"
            "Then ask for dishes, for example: `light soup without peanuts`."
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
        await cl.Message(content=f"Done, using user profile `{parsed_user_id}`.").send()
        return

    if parsed_email:
        try:
            profile = await client.lookup_profile(email=parsed_email)
        except Exception as error:
            await _send_backend_error(error)
            return
        cl.user_session.set("user_id", profile["user_id"])
        await cl.Message(content=f"Found `{parsed_email}`. Using user_id `{profile['user_id']}`.").send()
        return

    if not user_id:
        await cl.Message(content="First set `user_id` (`/user 1`) or email (`/email demo@example.com`).").send()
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
