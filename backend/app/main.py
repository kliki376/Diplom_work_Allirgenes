import time
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from .config import get_settings
from .database import Base, SessionLocal, engine
from .routers import (
    agents_router,
    catalog_router,
    events_router,
    knowledge_router,
    orders_router,
    profile_router,
    recommendations_router,
    search_router,
    webhooks_router,
)
from . import models  # noqa: F401
from .services import track_event

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Food Delivery Personalization API",
    description="AI-powered personalized food recommendation system with allergen filtering",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def record_api_metrics(request, call_next):
    started_at = time.perf_counter()
    status_code = 500
    try:
        response = await call_next(request)
        status_code = response.status_code
        return response
    finally:
        path = request.url.path
        if path.startswith(("/api", "/health")):
            duration_ms = round((time.perf_counter() - started_at) * 1000, 2)
            try:
                with SessionLocal() as db:
                    track_event(
                        db,
                        event_name="api_request_completed",
                        payload={
                            "method": request.method,
                            "path": path,
                            "status_code": status_code,
                            "duration_ms": duration_ms,
                        },
                    )
                    db.commit()
            except Exception:
                pass


@app.get("/")
async def root():
    return {
        "message": "Food Delivery Personalization API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    db_status = "disconnected"
    try:
        with SessionLocal() as db:
            db.execute(text("SELECT 1"))
        db_status = "connected"
    except SQLAlchemyError:
        db_status = "disconnected"

    return {"status": "healthy" if db_status == "connected" else "degraded", "database": db_status}


app.include_router(profile_router)
app.include_router(catalog_router)
app.include_router(orders_router)
app.include_router(webhooks_router)
app.include_router(search_router)
app.include_router(recommendations_router)
app.include_router(agents_router)
app.include_router(events_router)
app.include_router(knowledge_router)

frontend_dir = Path(__file__).resolve().parents[2] / "frontend"
if frontend_dir.exists():
    app.mount("/site", StaticFiles(directory=str(frontend_dir), html=True), name="site")
