"""
SQLAlchemy Database Models
"""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from database.base import Base


class User(Base):
    """User model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    full_name = Column(String)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="user")  # admin, user, viewer
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    sensors = relationship("Sensor", back_populates="owner")
    crops = relationship("Crop", back_populates="owner")


class Sensor(Base):
    """Sensor model"""
    __tablename__ = "sensors"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)  # temperature, humidity, soil_moisture, etc.
    location = Column(String)
    status = Column(String, default="active")  # active, inactive, maintenance
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    owner = relationship("User", back_populates="sensors")
    data = relationship("SensorData", back_populates="sensor", cascade="all, delete-orphan")


class SensorData(Base):
    """Sensor data readings"""
    __tablename__ = "sensor_data"
    
    id = Column(Integer, primary_key=True, index=True)
    sensor_id = Column(Integer, ForeignKey("sensors.id"), nullable=False)
    value = Column(Float, nullable=False)
    unit = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    sensor = relationship("Sensor", back_populates="data")


class Crop(Base):
    """Crop model"""
    __tablename__ = "crops"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    variety = Column(String)
    planting_date = Column(DateTime)
    expected_harvest_date = Column(DateTime)
    area = Column(Float)  # in hectares or acres
    status = Column(String, default="growing")  # planted, growing, harvested
    user_id = Column(Integer, ForeignKey("users.id"))
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    owner = relationship("User", back_populates="crops")
    irrigation_schedules = relationship("IrrigationSchedule", back_populates="crop")


class IrrigationSchedule(Base):
    """Irrigation schedule"""
    __tablename__ = "irrigation_schedules"
    
    id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("crops.id"))
    name = Column(String, nullable=False)
    schedule_type = Column(String)  # daily, weekly, custom
    duration_minutes = Column(Integer)
    water_amount = Column(Float)  # in liters
    is_active = Column(Boolean, default=True)
    start_time = Column(String)  # Time in HH:MM format
    days = Column(String)  # Comma-separated days or schedule pattern
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    crop = relationship("Crop", back_populates="irrigation_schedules")
    logs = relationship("IrrigationLog", back_populates="schedule")


class IrrigationLog(Base):
    """Irrigation execution log"""
    __tablename__ = "irrigation_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    schedule_id = Column(Integer, ForeignKey("irrigation_schedules.id"))
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime)
    water_used = Column(Float)  # in liters
    status = Column(String)  # completed, failed, in_progress
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    schedule = relationship("IrrigationSchedule", back_populates="logs")


class Weather(Base):
    """Weather data"""
    __tablename__ = "weather"
    
    id = Column(Integer, primary_key=True, index=True)
    location = Column(String, nullable=False)
    temperature = Column(Float)
    humidity = Column(Float)
    precipitation = Column(Float)
    wind_speed = Column(Float)
    conditions = Column(String)
    forecast_date = Column(DateTime)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)


class Alert(Base):
    """Alert/Notification model"""
    __tablename__ = "alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    message = Column(Text, nullable=False)
    type = Column(String)  # warning, info, critical, success
    severity = Column(String)  # low, medium, high, critical
    is_read = Column(Boolean, default=False)
    source = Column(String)  # sensor, weather, irrigation, system
    extra_data = Column(JSON)  # Additional data as JSON (renamed from metadata)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    resolved_at = Column(DateTime)
