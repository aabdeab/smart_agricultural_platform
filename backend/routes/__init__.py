"""
API Routes Package
"""
from .auth import router as auth_router
from .users import router as users_router
from .sensors import router as sensors_router
from .irrigation import router as irrigation_router
from .crops import router as crops_router
from .weather import router as weather_router
from .alerts import router as alerts_router
from .analytics import router as analytics_router

__all__ = [
    "auth_router",
    "users_router",
    "sensors_router",
    "irrigation_router",
    "crops_router",
    "weather_router",
    "alerts_router",
    "analytics_router"
]
