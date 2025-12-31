"""
FastAPI Main Application
Smart Agricultural Platform Backend
"""
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import uvicorn
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Import routers
from routes import (
    auth_router,
    sensors_router,
    irrigation_router,
    crops_router,
    weather_router,
    alerts_router,
    analytics_router,
    users_router
)

# Import database
from database.base import engine, Base, get_db
from database.init_db import init_database

# Import middleware
from middleware.error_handler import error_handler_middleware


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events"""
    # Startup
    print("🌱 Starting Smart Agricultural Platform...")
    Base.metadata.create_all(bind=engine)
    init_database()
    print("✅ Database initialized successfully!")
    yield
    # Shutdown
    print("🛑 Shutting down Smart Agricultural Platform...")


# Initialize FastAPI app
app = FastAPI(
    title="Smart Agricultural Platform API",
    description="AI-powered agricultural monitoring and management system",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Configuration
allowed_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:8501").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add custom error handler middleware
app.middleware("http")(error_handler_middleware)

# Include routers
app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
app.include_router(users_router, prefix="/api/users", tags=["Users"])
app.include_router(sensors_router, prefix="/api/sensors", tags=["Sensors"])
app.include_router(irrigation_router, prefix="/api/irrigation", tags=["Irrigation"])
app.include_router(crops_router, prefix="/api/crops", tags=["Crops"])
app.include_router(weather_router, prefix="/api/weather", tags=["Weather"])
app.include_router(alerts_router, prefix="/api/alerts", tags=["Alerts"])
app.include_router(analytics_router, prefix="/api/analytics", tags=["Analytics"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Smart Agricultural Platform API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "database": "connected"
    }


if __name__ == "__main__":
    host = os.getenv("BACKEND_HOST", "0.0.0.0")
    port = int(os.getenv("BACKEND_PORT", 8001))
    
    uvicorn.run(
        "backend.main:app",
        host=host,
        port=port,
        reload=True,
        log_level="info"
    )
