"""
Decision Logic for Smart Agriculture
Provides irrigation and fertilization recommendations based on sensor data
"""
from typing import Dict, List, Tuple
from datetime import datetime


class DecisionEngine:
    """Agricultural decision engine for recommendations"""
    
    # Optimal ranges for different parameters
    OPTIMAL_RANGES = {
        "soil_moisture": {"min": 60, "max": 80, "unit": "%"},
        "temperature": {"min": 18, "max": 28, "unit": "°C"},
        "humidity": {"min": 50, "max": 70, "unit": "%"}
    }
    
    @staticmethod
    def evaluate_irrigation(soil_moisture: float, temperature: float, humidity: float) -> Dict:
        """
        Evaluate irrigation needs based on sensor data
        
        Args:
            soil_moisture: Current soil moisture percentage (0-100)
            temperature: Current temperature in Celsius
            humidity: Current air humidity percentage (0-100)
        
        Returns:
            Dictionary with recommendation, urgency, and explanation
        """
        recommendations = []
        urgency = "normal"
        action = "monitor"
        water_amount = 0
        
        # Evaluate soil moisture
        if soil_moisture < 30:
            urgency = "critical"
            action = "irrigate_now"
            water_amount = 150
            recommendations.append("Critical: Soil moisture is very low. Immediate irrigation required.")
        elif soil_moisture < 60:
            urgency = "high"
            action = "irrigate_soon"
            water_amount = 100
            recommendations.append("Warning: Soil moisture below optimal level. Schedule irrigation soon.")
        elif soil_moisture > 90:
            urgency = "medium"
            action = "stop_irrigation"
            water_amount = 0
            recommendations.append("Caution: Soil is oversaturated. Risk of root rot. Stop irrigation.")
        else:
            recommendations.append("Soil moisture is within optimal range (60-80%).")
        
        # Temperature adjustments
        if temperature > 30:
            recommendations.append(f"High temperature ({temperature}°C) increases water evaporation. Consider evening irrigation.")
            if action == "irrigate_soon":
                water_amount += 20
        elif temperature < 15:
            recommendations.append(f"Low temperature ({temperature}°C) reduces water needs.")
            if water_amount > 0:
                water_amount -= 10
        
        # Humidity adjustments
        if humidity < 40:
            recommendations.append(f"Low humidity ({humidity}%) increases water stress. Monitor closely.")
            if water_amount > 0:
                water_amount += 10
        elif humidity > 80:
            recommendations.append(f"High humidity ({humidity}%) reduces evaporation. Reduce water amount.")
            if water_amount > 0:
                water_amount -= 15
        
        return {
            "action": action,
            "urgency": urgency,
            "water_amount_liters": max(0, water_amount),
            "recommendations": recommendations,
            "explanation": f"Based on soil moisture {soil_moisture}%, temperature {temperature}°C, and humidity {humidity}%",
            "timestamp": datetime.utcnow().isoformat()
        }
    
    @staticmethod
    def evaluate_fertilization(soil_ph: float = 7.0, crop_type: str = "general") -> Dict:
        """
        Evaluate fertilization needs
        
        Args:
            soil_ph: Current soil pH level
            crop_type: Type of crop being grown
        
        Returns:
            Dictionary with fertilization recommendations
        """
        recommendations = []
        fertilizer_type = None
        amount = 0
        
        # pH evaluation
        if soil_ph < 6.0:
            recommendations.append(f"Soil is acidic (pH {soil_ph}). Consider lime application to raise pH.")
            fertilizer_type = "lime"
            amount = 50
        elif soil_ph > 7.5:
            recommendations.append(f"Soil is alkaline (pH {soil_ph}). Consider sulfur application to lower pH.")
            fertilizer_type = "sulfur"
            amount = 30
        else:
            recommendations.append(f"Soil pH ({soil_ph}) is within acceptable range (6.0-7.5).")
        
        # Crop-specific recommendations
        if crop_type.lower() in ["tomato", "tomatoes"]:
            recommendations.append("Tomatoes benefit from calcium supplementation to prevent blossom end rot.")
            if not fertilizer_type:
                fertilizer_type = "calcium"
                amount = 25
        elif crop_type.lower() in ["corn", "maize"]:
            recommendations.append("Corn requires high nitrogen. Apply nitrogen-rich fertilizer.")
            if not fertilizer_type:
                fertilizer_type = "nitrogen"
                amount = 75
        elif crop_type.lower() in ["wheat"]:
            recommendations.append("Wheat benefits from balanced NPK fertilizer during tillering stage.")
            if not fertilizer_type:
                fertilizer_type = "npk_balanced"
                amount = 60
        
        return {
            "fertilizer_type": fertilizer_type,
            "amount_kg_per_hectare": amount,
            "recommendations": recommendations,
            "explanation": f"Based on soil pH {soil_ph} and crop type '{crop_type}'",
            "timestamp": datetime.utcnow().isoformat()
        }
    
    @staticmethod
    def check_alerts(sensor_data: Dict) -> List[Dict]:
        """
        Check sensor data and generate alerts
        
        Args:
            sensor_data: Dictionary with sensor readings
        
        Returns:
            List of alert dictionaries
        """
        alerts = []
        
        # Temperature alerts
        temp = sensor_data.get("temperature")
        if temp is not None:
            if temp > 35:
                alerts.append({
                    "title": "Critical High Temperature",
                    "message": f"Temperature has reached {temp}°C. Crops may experience heat stress.",
                    "severity": "critical",
                    "type": "warning",
                    "source": "sensor"
                })
            elif temp < 5:
                alerts.append({
                    "title": "Frost Risk",
                    "message": f"Temperature has dropped to {temp}°C. Risk of frost damage.",
                    "severity": "high",
                    "type": "warning",
                    "source": "sensor"
                })
        
        # Soil moisture alerts
        moisture = sensor_data.get("soil_moisture")
        if moisture is not None:
            if moisture < 30:
                alerts.append({
                    "title": "Critical Drought Risk",
                    "message": f"Soil moisture is critically low at {moisture}%. Immediate irrigation needed.",
                    "severity": "critical",
                    "type": "critical",
                    "source": "sensor"
                })
            elif moisture > 90:
                alerts.append({
                    "title": "Overwatering Alert",
                    "message": f"Soil moisture is very high at {moisture}%. Risk of waterlogging.",
                    "severity": "high",
                    "type": "warning",
                    "source": "sensor"
                })
        
        # Humidity alerts
        humidity = sensor_data.get("humidity")
        if humidity is not None:
            if humidity < 30:
                alerts.append({
                    "title": "Low Humidity Warning",
                    "message": f"Air humidity is low at {humidity}%. Increased watering may be needed.",
                    "severity": "medium",
                    "type": "info",
                    "source": "sensor"
                })
            elif humidity > 85:
                alerts.append({
                    "title": "High Humidity Alert",
                    "message": f"Air humidity is high at {humidity}%. Monitor for fungal diseases.",
                    "severity": "medium",
                    "type": "warning",
                    "source": "sensor"
                })
        
        return alerts
    
    @staticmethod
    def get_optimal_irrigation_schedule(crop_type: str, season: str = "summer") -> Dict:
        """
        Get recommended irrigation schedule for crop type and season
        
        Args:
            crop_type: Type of crop
            season: Current season
        
        Returns:
            Recommended irrigation schedule
        """
        schedules = {
            "wheat": {
                "summer": {"frequency": "daily", "duration_minutes": 30, "time": "06:00"},
                "winter": {"frequency": "every_2_days", "duration_minutes": 20, "time": "08:00"}
            },
            "corn": {
                "summer": {"frequency": "daily", "duration_minutes": 45, "time": "06:00"},
                "winter": {"frequency": "every_3_days", "duration_minutes": 25, "time": "08:00"}
            },
            "tomatoes": {
                "summer": {"frequency": "daily", "duration_minutes": 35, "time": "06:30"},
                "winter": {"frequency": "every_2_days", "duration_minutes": 25, "time": "07:00"}
            },
            "default": {
                "summer": {"frequency": "daily", "duration_minutes": 30, "time": "06:00"},
                "winter": {"frequency": "every_2_days", "duration_minutes": 20, "time": "08:00"}
            }
        }
        
        crop_schedule = schedules.get(crop_type.lower(), schedules["default"])
        season_schedule = crop_schedule.get(season.lower(), crop_schedule.get("summer"))
        
        return {
            "crop_type": crop_type,
            "season": season,
            "recommended_schedule": season_schedule,
            "explanation": f"Optimal irrigation schedule for {crop_type} during {season} season"
        }
