"""
Pydantic Schemas for Request/Response Models
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


# ============ User Schemas ============
class UserBase(BaseModel):
    email: EmailStr
    username: str
    full_name: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    password: Optional[str] = None


class UserResponse(UserBase):
    id: int
    role: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    username: Optional[str] = None


# ============ Sensor Schemas ============
class SensorBase(BaseModel):
    name: str
    type: str
    location: Optional[str] = None


class SensorCreate(SensorBase):
    pass


class SensorUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    location: Optional[str] = None
    status: Optional[str] = None


class SensorResponse(SensorBase):
    id: int
    status: str
    user_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class SensorDataCreate(BaseModel):
    sensor_id: int
    value: float
    unit: Optional[str] = None


class SensorDataResponse(BaseModel):
    id: int
    sensor_id: int
    value: float
    unit: Optional[str] = None
    timestamp: datetime
    
    class Config:
        from_attributes = True


# ============ Crop Schemas ============
class CropBase(BaseModel):
    name: str
    variety: Optional[str] = None
    planting_date: Optional[datetime] = None
    expected_harvest_date: Optional[datetime] = None
    area: Optional[float] = None
    notes: Optional[str] = None


class CropCreate(CropBase):
    pass


class CropUpdate(BaseModel):
    name: Optional[str] = None
    variety: Optional[str] = None
    expected_harvest_date: Optional[datetime] = None
    area: Optional[float] = None
    status: Optional[str] = None
    notes: Optional[str] = None


class CropResponse(CropBase):
    id: int
    status: str
    user_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============ Irrigation Schemas ============
class IrrigationScheduleBase(BaseModel):
    crop_id: int
    name: str
    schedule_type: str
    duration_minutes: int
    water_amount: Optional[float] = None
    start_time: str
    days: str


class IrrigationScheduleCreate(IrrigationScheduleBase):
    pass


class IrrigationScheduleUpdate(BaseModel):
    name: Optional[str] = None
    schedule_type: Optional[str] = None
    duration_minutes: Optional[int] = None
    water_amount: Optional[float] = None
    is_active: Optional[bool] = None
    start_time: Optional[str] = None
    days: Optional[str] = None


class IrrigationScheduleResponse(IrrigationScheduleBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class IrrigationLogResponse(BaseModel):
    id: int
    schedule_id: int
    start_time: datetime
    end_time: Optional[datetime] = None
    water_used: Optional[float] = None
    status: str
    notes: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============ Weather Schemas ============
class WeatherCreate(BaseModel):
    location: str
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    precipitation: Optional[float] = None
    wind_speed: Optional[float] = None
    conditions: Optional[str] = None
    forecast_date: Optional[datetime] = None


class WeatherResponse(BaseModel):
    id: int
    location: str
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    precipitation: Optional[float] = None
    wind_speed: Optional[float] = None
    conditions: Optional[str] = None
    forecast_date: Optional[datetime] = None
    timestamp: datetime
    
    class Config:
        from_attributes = True


# ============ Alert Schemas ============
class AlertCreate(BaseModel):
    title: str
    message: str
    type: str
    severity: str
    source: str
    extra_data: Optional[Dict[str, Any]] = None


class AlertUpdate(BaseModel):
    is_read: Optional[bool] = None
    resolved_at: Optional[datetime] = None


class AlertResponse(BaseModel):
    id: int
    title: str
    message: str
    type: str
    severity: str
    is_read: bool
    source: str
    extra_data: Optional[Dict[str, Any]] = None
    created_at: datetime
    resolved_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


# ============ Analytics Schemas ============
class AnalyticsResponse(BaseModel):
    total_sensors: int
    active_sensors: int
    total_crops: int
    total_alerts: int
    unread_alerts: int
    recent_sensor_data: List[SensorDataResponse]
    recent_alerts: List[AlertResponse]
