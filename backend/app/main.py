from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from .config import get_settings
from .database import Base, SessionLocal, engine
from .routers import (
    agents_router,
    knowledge_router,
    profile_router,
    recommendations_router,
    search_router,
    webhooks_router,
)
from . import models  # noqa: F401

settings = get_settings()

app = FastAPI(
    title="Food Delivery Personalization API",
    description="AI-powered personalized food recommendation system with allergen filtering",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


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
app.include_router(webhooks_router)
app.include_router(search_router)
app.include_router(recommendations_router)
app.include_router(agents_router)
app.include_router(knowledge_router)
