"""
Weather Data Routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta
import requests
import os

from database.base import get_db
from database.models import Weather, User
from schemas.schemas import WeatherCreate, WeatherResponse
from auth.security import get_current_active_user

router = APIRouter()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")


@router.get("/", response_model=List[WeatherResponse])
async def get_weather_data(
    location: str = "default",
    days: int = 7,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get weather data for location"""
    since = datetime.utcnow() - timedelta(days=days)
    weather_data = db.query(Weather).filter(
        Weather.location == location,
        Weather.timestamp >= since
    ).order_by(Weather.timestamp.desc()).all()
    
    return weather_data


@router.get("/current/{location}", response_model=WeatherResponse)
async def get_current_weather(
    location: str,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get current weather for location"""
    # Try to get recent weather from database
    recent_weather = db.query(Weather).filter(
        Weather.location == location,
        Weather.timestamp >= datetime.utcnow() - timedelta(hours=1)
    ).order_by(Weather.timestamp.desc()).first()
    
    if recent_weather:
        return recent_weather
    
    # If no recent data, fetch from API (if API key is configured)
    if WEATHER_API_KEY and WEATHER_API_KEY != "your-weather-api-key-here":
        try:
            # Example using OpenWeatherMap API
            url = f"https://api.openweathermap.org/data/2.5/weather"
            params = {
                "q": location,
                "appid": WEATHER_API_KEY,
                "units": "metric"
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            # Save to database
            weather = Weather(
                location=location,
                temperature=data["main"]["temp"],
                humidity=data["main"]["humidity"],
                wind_speed=data["wind"]["speed"],
                conditions=data["weather"][0]["description"],
                precipitation=data.get("rain", {}).get("1h", 0)
            )
            db.add(weather)
            db.commit()
            db.refresh(weather)
            return weather
        
        except Exception as e:
            print(f"Error fetching weather: {e}")
    
    # Return mock data if no API key or API call failed
    mock_weather = Weather(
        location=location,
        temperature=22.5,
        humidity=65.0,
        wind_speed=5.2,
        conditions="Partly cloudy",
        precipitation=0.0
    )
    db.add(mock_weather)
    db.commit()
    db.refresh(mock_weather)
    return mock_weather


@router.post("/", response_model=WeatherResponse, status_code=status.HTTP_201_CREATED)
async def add_weather_data(
    weather: WeatherCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Add weather data manually"""
    db_weather = Weather(**weather.dict())
    db.add(db_weather)
    db.commit()
    db.refresh(db_weather)
    return db_weather
