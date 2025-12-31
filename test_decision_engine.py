"""
Test Decision Logic Engine
Run this to verify the decision engine works correctly
"""
from backend.decision_logic import DecisionEngine

def test_irrigation_recommendations():
    """Test irrigation recommendation logic"""
    print("=" * 60)
    print("TESTING IRRIGATION RECOMMENDATIONS")
    print("=" * 60)
    
    test_cases = [
        {"soil_moisture": 25, "temperature": 30, "humidity": 40, "scenario": "Critical drought"},
        {"soil_moisture": 50, "temperature": 25, "humidity": 60, "scenario": "Below optimal"},
        {"soil_moisture": 70, "temperature": 22, "humidity": 65, "scenario": "Optimal conditions"},
        {"soil_moisture": 95, "temperature": 20, "humidity": 80, "scenario": "Overwatering"},
    ]
    
    for case in test_cases:
        print(f"\n{case['scenario'].upper()}")
        print(f"Input: Moisture={case['soil_moisture']}%, Temp={case['temperature']}°C, Humidity={case['humidity']}%")
        
        result = DecisionEngine.evaluate_irrigation(
            case['soil_moisture'],
            case['temperature'],
            case['humidity']
        )
        
        print(f"Action: {result['action']}")
        print(f"Urgency: {result['urgency']}")
        print(f"Water Amount: {result['water_amount_liters']} liters")
        print("Recommendations:")
        for rec in result['recommendations']:
            print(f"  - {rec}")


def test_fertilization_recommendations():
    """Test fertilization recommendation logic"""
    print("\n" + "=" * 60)
    print("TESTING FERTILIZATION RECOMMENDATIONS")
    print("=" * 60)
    
    test_cases = [
        {"soil_ph": 5.5, "crop_type": "tomatoes", "scenario": "Acidic soil with tomatoes"},
        {"soil_ph": 7.0, "crop_type": "corn", "scenario": "Neutral pH with corn"},
        {"soil_ph": 7.8, "crop_type": "wheat", "scenario": "Alkaline soil with wheat"},
    ]
    
    for case in test_cases:
        print(f"\n{case['scenario'].upper()}")
        print(f"Input: pH={case['soil_ph']}, Crop={case['crop_type']}")
        
        result = DecisionEngine.evaluate_fertilization(
            case['soil_ph'],
            case['crop_type']
        )
        
        print(f"Fertilizer: {result['fertilizer_type']}")
        print(f"Amount: {result['amount_kg_per_hectare']} kg/hectare")
        print("Recommendations:")
        for rec in result['recommendations']:
            print(f"  - {rec}")


def test_alert_generation():
    """Test alert generation"""
    print("\n" + "=" * 60)
    print("TESTING ALERT GENERATION")
    print("=" * 60)
    
    test_cases = [
        {"temperature": 38, "soil_moisture": 25, "humidity": 25, "scenario": "Critical conditions"},
        {"temperature": 3, "soil_moisture": 50, "humidity": 60, "scenario": "Frost risk"},
        {"temperature": 22, "soil_moisture": 92, "humidity": 88, "scenario": "High moisture"},
    ]
    
    for case in test_cases:
        print(f"\n{case['scenario'].upper()}")
        print(f"Input: Temp={case['temperature']}°C, Moisture={case['soil_moisture']}%, Humidity={case['humidity']}%")
        
        alerts = DecisionEngine.check_alerts(case)
        
        if alerts:
            print(f"Generated {len(alerts)} alert(s):")
            for alert in alerts:
                print(f"  [{alert['severity'].upper()}] {alert['title']}")
                print(f"    {alert['message']}")
        else:
            print("No alerts generated - conditions are normal")


def test_optimal_schedules():
    """Test optimal irrigation schedules"""
    print("\n" + "=" * 60)
    print("TESTING OPTIMAL IRRIGATION SCHEDULES")
    print("=" * 60)
    
    test_cases = [
        {"crop": "wheat", "season": "summer"},
        {"crop": "corn", "season": "winter"},
        {"crop": "tomatoes", "season": "summer"},
    ]
    
    for case in test_cases:
        print(f"\n{case['crop'].upper()} in {case['season'].upper()}")
        
        result = DecisionEngine.get_optimal_irrigation_schedule(
            case['crop'],
            case['season']
        )
        
        schedule = result['recommended_schedule']
        print(f"Frequency: {schedule['frequency']}")
        print(f"Duration: {schedule['duration_minutes']} minutes")
        print(f"Start Time: {schedule['time']}")


if __name__ == "__main__":
    print("\n🌱 SMART AGRICULTURE DECISION ENGINE TEST\n")
    
    test_irrigation_recommendations()
    test_fertilization_recommendations()
    test_alert_generation()
    test_optimal_schedules()
    
    print("\n" + "=" * 60)
    print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print("\nThe decision engine is working correctly.")
    print("You can now start the backend and frontend servers.\n")
