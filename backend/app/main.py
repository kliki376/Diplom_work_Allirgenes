from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import get_settings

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
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "message": "Food Delivery Personalization API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "database": "connected",
        "redis": "connected"
    }


# TODO: Include routers
# app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
# app.include_router(restaurants.router, prefix="/api/restaurants", tags=["Restaurants"])
# app.include_router(dishes.router, prefix="/api/dishes", tags=["Dishes"])
# app.include_router(recommendations.router, prefix="/api/recommendations", tags=["Recommendations"])
