"""
Analytics Routes
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta

from database.base import get_db
from database.models import Sensor, SensorData, Crop, Alert, User
from schemas.schemas import AnalyticsResponse, SensorDataResponse, AlertResponse
from auth.security import get_current_active_user
from decision_logic import DecisionEngine

router = APIRouter()
decision_engine = DecisionEngine()


@router.get("/dashboard", response_model=AnalyticsResponse)
async def get_dashboard_analytics(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get dashboard analytics"""
    # Count sensors
    total_sensors = db.query(Sensor).filter(Sensor.user_id == current_user.id).count()
    active_sensors = db.query(Sensor).filter(
        Sensor.user_id == current_user.id,
        Sensor.status == "active"
    ).count()
    
    # Count crops
    total_crops = db.query(Crop).filter(Crop.user_id == current_user.id).count()
    
    # Count alerts
    total_alerts = db.query(Alert).count()
    unread_alerts = db.query(Alert).filter(Alert.is_read == False).count()
    
    # Get recent sensor data (last 24 hours)
    since = datetime.utcnow() - timedelta(hours=24)
    recent_sensor_data = db.query(SensorData).join(Sensor).filter(
        Sensor.user_id == current_user.id,
        SensorData.timestamp >= since
    ).order_by(SensorData.timestamp.desc()).limit(10).all()
    
    # Get recent alerts
    recent_alerts = db.query(Alert).order_by(Alert.created_at.desc()).limit(5).all()
    
    return {
        "total_sensors": total_sensors,
        "active_sensors": active_sensors,
        "total_crops": total_crops,
        "total_alerts": total_alerts,
        "unread_alerts": unread_alerts,
        "recent_sensor_data": recent_sensor_data,
        "recent_alerts": recent_alerts
    }


@router.get("/sensor-statistics/{sensor_id}")
async def get_sensor_statistics(
    sensor_id: int,
    hours: int = 24,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get sensor statistics"""
    # Verify sensor belongs to user
    sensor = db.query(Sensor).filter(
        Sensor.id == sensor_id,
        Sensor.user_id == current_user.id
    ).first()
    
    if not sensor:
        return {"error": "Sensor not found"}
    
    # Get data from last N hours
    since = datetime.utcnow() - timedelta(hours=hours)
    data = db.query(SensorData).filter(
        SensorData.sensor_id == sensor_id,
        SensorData.timestamp >= since
    ).all()
    
    if not data:
        return {
            "sensor_id": sensor_id,
            "sensor_name": sensor.name,
            "count": 0,
            "average": 0,
            "min": 0,
            "max": 0,
            "latest": 0
        }
    
    values = [d.value for d in data]
    
    return {
        "sensor_id": sensor_id,
        "sensor_name": sensor.name,
        "sensor_type": sensor.type,
        "count": len(values),
        "average": sum(values) / len(values),
        "min": min(values),
        "max": max(values),
        "latest": values[0] if values else 0,
        "unit": data[0].unit if data else None
    }


@router.post("/recommendations/irrigation")
async def get_irrigation_recommendation(
    soil_moisture: float,
    temperature: float,
    humidity: float,
    current_user: User = Depends(get_current_active_user)
):
    """Get irrigation recommendation based on current conditions"""
    recommendation = decision_engine.evaluate_irrigation(
        soil_moisture=soil_moisture,
        temperature=temperature,
        humidity=humidity
    )
    return recommendation


@router.post("/recommendations/fertilization")
async def get_fertilization_recommendation(
    soil_ph: float = 7.0,
    crop_type: str = "general",
    current_user: User = Depends(get_current_active_user)
):
    """Get fertilization recommendation"""
    recommendation = decision_engine.evaluate_fertilization(
        soil_ph=soil_ph,
        crop_type=crop_type
    )
    return recommendation


@router.get("/recommendations/schedule/{crop_type}")
async def get_optimal_schedule(
    crop_type: str,
    season: str = "summer",
    current_user: User = Depends(get_current_active_user)
):
    """Get optimal irrigation schedule for crop"""
    schedule = decision_engine.get_optimal_irrigation_schedule(
        crop_type=crop_type,
        season=season
    )
    return schedule
