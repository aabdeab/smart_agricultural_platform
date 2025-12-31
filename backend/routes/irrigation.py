"""
Irrigation Management Routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from database.base import get_db
from database.models import IrrigationSchedule, IrrigationLog, Crop, User
from schemas.schemas import (
    IrrigationScheduleCreate,
    IrrigationScheduleUpdate,
    IrrigationScheduleResponse,
    IrrigationLogResponse
)
from auth.security import get_current_active_user

router = APIRouter()


@router.get("/schedules", response_model=List[IrrigationScheduleResponse])
async def list_schedules(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """List all irrigation schedules"""
    schedules = db.query(IrrigationSchedule).join(Crop).filter(
        Crop.user_id == current_user.id
    ).offset(skip).limit(limit).all()
    return schedules


@router.post("/schedules", response_model=IrrigationScheduleResponse, status_code=status.HTTP_201_CREATED)
async def create_schedule(
    schedule: IrrigationScheduleCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Create irrigation schedule"""
    # Verify crop exists and belongs to user
    crop = db.query(Crop).filter(
        Crop.id == schedule.crop_id,
        Crop.user_id == current_user.id
    ).first()
    
    if not crop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Crop not found"
        )
    
    db_schedule = IrrigationSchedule(**schedule.dict())
    db.add(db_schedule)
    db.commit()
    db.refresh(db_schedule)
    return db_schedule


@router.get("/schedules/{schedule_id}", response_model=IrrigationScheduleResponse)
async def get_schedule(
    schedule_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get irrigation schedule"""
    schedule = db.query(IrrigationSchedule).join(Crop).filter(
        IrrigationSchedule.id == schedule_id,
        Crop.user_id == current_user.id
    ).first()
    
    if not schedule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Schedule not found"
        )
    
    return schedule


@router.put("/schedules/{schedule_id}", response_model=IrrigationScheduleResponse)
async def update_schedule(
    schedule_id: int,
    schedule_update: IrrigationScheduleUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Update irrigation schedule"""
    schedule = db.query(IrrigationSchedule).join(Crop).filter(
        IrrigationSchedule.id == schedule_id,
        Crop.user_id == current_user.id
    ).first()
    
    if not schedule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Schedule not found"
        )
    
    for field, value in schedule_update.dict(exclude_unset=True).items():
        setattr(schedule, field, value)
    
    db.commit()
    db.refresh(schedule)
    return schedule


@router.delete("/schedules/{schedule_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_schedule(
    schedule_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Delete irrigation schedule"""
    schedule = db.query(IrrigationSchedule).join(Crop).filter(
        IrrigationSchedule.id == schedule_id,
        Crop.user_id == current_user.id
    ).first()
    
    if not schedule:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Schedule not found"
        )
    
    db.delete(schedule)
    db.commit()
    return None


@router.get("/logs", response_model=List[IrrigationLogResponse])
async def list_logs(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """List irrigation logs"""
    logs = db.query(IrrigationLog).join(IrrigationSchedule).join(Crop).filter(
        Crop.user_id == current_user.id
    ).order_by(IrrigationLog.start_time.desc()).offset(skip).limit(limit).all()
    return logs
