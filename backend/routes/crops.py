"""
Crop Management Routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database.base import get_db
from database.models import Crop, User
from schemas.schemas import CropCreate, CropUpdate, CropResponse
from auth.security import get_current_active_user

router = APIRouter()


@router.get("/", response_model=List[CropResponse])
async def list_crops(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """List all crops for current user"""
    crops = db.query(Crop).filter(Crop.user_id == current_user.id).offset(skip).limit(limit).all()
    return crops


@router.post("/", response_model=CropResponse, status_code=status.HTTP_201_CREATED)
async def create_crop(
    crop: CropCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Create a new crop"""
    db_crop = Crop(**crop.dict(), user_id=current_user.id)
    db.add(db_crop)
    db.commit()
    db.refresh(db_crop)
    return db_crop


@router.get("/{crop_id}", response_model=CropResponse)
async def get_crop(
    crop_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get crop by ID"""
    crop = db.query(Crop).filter(
        Crop.id == crop_id,
        Crop.user_id == current_user.id
    ).first()
    
    if not crop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Crop not found"
        )
    
    return crop


@router.put("/{crop_id}", response_model=CropResponse)
async def update_crop(
    crop_id: int,
    crop_update: CropUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Update crop"""
    crop = db.query(Crop).filter(
        Crop.id == crop_id,
        Crop.user_id == current_user.id
    ).first()
    
    if not crop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Crop not found"
        )
    
    for field, value in crop_update.dict(exclude_unset=True).items():
        setattr(crop, field, value)
    
    db.commit()
    db.refresh(crop)
    return crop


@router.delete("/{crop_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_crop(
    crop_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Delete crop"""
    crop = db.query(Crop).filter(
        Crop.id == crop_id,
        Crop.user_id == current_user.id
    ).first()
    
    if not crop:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Crop not found"
        )
    
    db.delete(crop)
    db.commit()
    return None
