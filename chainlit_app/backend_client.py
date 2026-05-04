from __future__ import annotations

import os
from typing import Any

import httpx


BACKEND_API_URL = os.getenv("BACKEND_API_URL", "http://localhost:8000")


class BackendClient:
    def __init__(self, base_url: str = BACKEND_API_URL) -> None:
        self.base_url = base_url.rstrip("/")

    async def search(self, user_id: int, query: str, limit: int = 5) -> dict[str, Any]:
        return await self._get(
            "/api/search",
            params={"user_id": user_id, "q": query, "limit": limit},
        )

    async def recommendations(self, user_id: int, query: str = "", limit: int = 5) -> dict[str, Any]:
        return await self._get(
            "/api/recommendations",
            params={"user_id": user_id, "q": query, "limit": limit},
        )

    async def history(self, user_id: int, limit: int = 5) -> dict[str, Any]:
        return await self._get(
            f"/api/profile/{user_id}/history",
            params={"limit": limit},
        )

    async def lookup_profile(self, email: str | None = None, external_id: str | None = None) -> dict[str, Any]:
        params = {}
        if email:
            params["email"] = email
        if external_id:
            params["external_id"] = external_id
        return await self._get("/api/profile/lookup/by-identity", params=params)

    async def event(self, event_name: str, user_id: int | None = None, payload: dict[str, Any] | None = None) -> None:
        await self._post(
            "/api/events",
            json={
                "event_name": event_name,
                "user_id": user_id,
                "payload": payload or {},
            },
        )

    async def _get(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(f"{self.base_url}{path}", params=params)
            response.raise_for_status()
            return response.json()

    async def _post(self, path: str, json: dict[str, Any]) -> dict[str, Any]:
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(f"{self.base_url}{path}", json=json)
            response.raise_for_status()
            return response.json()
