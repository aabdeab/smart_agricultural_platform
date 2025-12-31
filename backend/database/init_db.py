"""
Database Initialization Script
Creates initial data and admin user
"""

from database.base import SessionLocal, engine, Base
from database.models import User, Sensor, Crop, Alert
from auth.security import get_password_hash
from datetime import datetime, timedelta
import random


def init_database():
    """Initialize database with sample data"""
    db = SessionLocal()
    
    try:
        # Check if admin user exists
        admin = db.query(User).filter(User.email == "admin@smartagri.com").first()
        
        if not admin:
            # Create admin user
            admin = User(
                email="admin@smartagri.com",
                username="admin",
                full_name="System Administrator",
                hashed_password=get_password_hash("admin123"),
                role="admin",
                is_active=True
            )
            db.add(admin)
            db.commit()
            db.refresh(admin)
            print("✅ Admin user created: admin@smartagri.com / admin123")
            
            # Create demo user
            demo_user = User(
                email="demo@smartagri.com",
                username="demo",
                full_name="Demo User",
                hashed_password=get_password_hash("demo123"),
                role="user",
                is_active=True
            )
            db.add(demo_user)
            db.commit()
            db.refresh(demo_user)
            print("✅ Demo user created: demo@smartagri.com / demo123")
            
            # Create sample sensors
            sensor_types = [
                ("Temperature Sensor 1", "temperature", "Field A"),
                ("Humidity Sensor 1", "humidity", "Field A"),
                ("Soil Moisture Sensor 1", "soil_moisture", "Field A"),
                ("Temperature Sensor 2", "temperature", "Field B"),
                ("Soil Moisture Sensor 2", "soil_moisture", "Field B"),
            ]
            
            for name, sensor_type, location in sensor_types:
                sensor = Sensor(
                    name=name,
                    type=sensor_type,
                    location=location,
                    status="active",
                    user_id=admin.id
                )
                db.add(sensor)
            
            db.commit()
            print("✅ Sample sensors created")
            
            # Create sample crops
            crops_data = [
                ("Wheat", "Winter Wheat", datetime.utcnow() - timedelta(days=60), datetime.utcnow() + timedelta(days=120), 5.5),
                ("Corn", "Sweet Corn", datetime.utcnow() - timedelta(days=45), datetime.utcnow() + timedelta(days=90), 3.2),
                ("Tomatoes", "Cherry Tomatoes", datetime.utcnow() - timedelta(days=30), datetime.utcnow() + timedelta(days=60), 1.8),
            ]
            
            for name, variety, plant_date, harvest_date, area in crops_data:
                crop = Crop(
                    name=name,
                    variety=variety,
                    planting_date=plant_date,
                    expected_harvest_date=harvest_date,
                    area=area,
                    status="growing",
                    user_id=admin.id,
                    notes=f"Sample {name} crop"
                )
                db.add(crop)
            
            db.commit()
            print("✅ Sample crops created")
            
            # Create sample alerts
            alerts_data = [
                ("Low Soil Moisture", "Soil moisture below optimal level in Field A", "warning", "medium", "sensor"),
                ("High Temperature Alert", "Temperature exceeds 35°C in Field B", "critical", "high", "sensor"),
                ("Irrigation Scheduled", "Irrigation scheduled for tomorrow at 6:00 AM", "info", "low", "irrigation"),
            ]
            
            for title, message, alert_type, severity, source in alerts_data:
                alert = Alert(
                    title=title,
                    message=message,
                    type=alert_type,
                    severity=severity,
                    source=source,
                    is_read=False
                )
                db.add(alert)
            
            db.commit()
            print("✅ Sample alerts created")
        
        else:
            print("ℹ️  Database already initialized")
    
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        db.rollback()
    
    finally:
        db.close()
