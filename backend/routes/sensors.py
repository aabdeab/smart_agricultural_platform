"""
Sensor Management Routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta

from database.base import get_db
from database.models import Sensor, SensorData, User
from schemas.schemas import (
    SensorCreate,
    SensorUpdate,
    SensorResponse,
    SensorDataCreate,
    SensorDataResponse
)
from auth.security import get_current_active_user

router = APIRouter()


@router.get("/", response_model=List[SensorResponse])
async def list_sensors(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """List all sensors for current user"""
    sensors = db.query(Sensor).filter(Sensor.user_id == current_user.id).offset(skip).limit(limit).all()
    return sensors


@router.post("/", response_model=SensorResponse, status_code=status.HTTP_201_CREATED)
async def create_sensor(
    sensor: SensorCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Create a new sensor"""
    db_sensor = Sensor(**sensor.dict(), user_id=current_user.id)
    db.add(db_sensor)
    db.commit()
    db.refresh(db_sensor)
    return db_sensor


@router.get("/{sensor_id}", response_model=SensorResponse)
async def get_sensor(
    sensor_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get sensor by ID"""
    sensor = db.query(Sensor).filter(
        Sensor.id == sensor_id,
        Sensor.user_id == current_user.id
    ).first()
    
    if not sensor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sensor not found"
        )
    
    return sensor


@router.put("/{sensor_id}", response_model=SensorResponse)
async def update_sensor(
    sensor_id: int,
    sensor_update: SensorUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Update sensor"""
    sensor = db.query(Sensor).filter(
        Sensor.id == sensor_id,
        Sensor.user_id == current_user.id
    ).first()
    
    if not sensor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sensor not found"
        )
    
    for field, value in sensor_update.dict(exclude_unset=True).items():
        setattr(sensor, field, value)
    
    db.commit()
    db.refresh(sensor)
    return sensor


@router.delete("/{sensor_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_sensor(
    sensor_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Delete sensor"""
    sensor = db.query(Sensor).filter(
        Sensor.id == sensor_id,
        Sensor.user_id == current_user.id
    ).first()
    
    if not sensor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sensor not found"
        )
    
    db.delete(sensor)
    db.commit()
    return None


# ============ Sensor Data Routes ============

@router.post("/{sensor_id}/data", response_model=SensorDataResponse, status_code=status.HTTP_201_CREATED)
async def add_sensor_data(
    sensor_id: int,
    data: SensorDataCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Add sensor data reading"""
    # Verify sensor exists and belongs to user
    sensor = db.query(Sensor).filter(
        Sensor.id == sensor_id,
        Sensor.user_id == current_user.id
    ).first()
    
    if not sensor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sensor not found"
        )
    
    db_data = SensorData(**data.dict())
    db.add(db_data)
    db.commit()
    db.refresh(db_data)
    return db_data


@router.get("/{sensor_id}/data", response_model=List[SensorDataResponse])
async def get_sensor_data(
    sensor_id: int,
    hours: int = 24,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get sensor data readings"""
    # Verify sensor exists and belongs to user
    sensor = db.query(Sensor).filter(
        Sensor.id == sensor_id,
        Sensor.user_id == current_user.id
    ).first()
    
    if not sensor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sensor not found"
        )
    
    # Get data from last N hours
    since = datetime.utcnow() - timedelta(hours=hours)
    data = db.query(SensorData).filter(
        SensorData.sensor_id == sensor_id,
        SensorData.timestamp >= since
    ).order_by(SensorData.timestamp.desc()).limit(limit).all()
    
    return data
