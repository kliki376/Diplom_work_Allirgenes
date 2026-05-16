from .agents import router as agents_router
from .catalog import router as catalog_router
from .events import router as events_router
from .knowledge import router as knowledge_router
from .orders import router as orders_router
from .profile import router as profile_router
from .recommendations import router as recommendations_router
from .search import router as search_router
from .webhooks import router as webhooks_router

__all__ = [
    "profile_router",
    "catalog_router",
    "agents_router",
    "events_router",
    "knowledge_router",
    "orders_router",
    "search_router",
    "recommendations_router",
    "webhooks_router",
]
