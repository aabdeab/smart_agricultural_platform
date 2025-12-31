"""
Streamlit Frontend Application
Smart Agricultural Platform
"""
import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json

# Configure page
st.set_page_config(
    page_title="Smart Agricultural Platform",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Configuration
API_BASE_URL = "http://localhost:8001/api"

# Session state initialization
if 'token' not in st.session_state:
    st.session_state.token = None
if 'user' not in st.session_state:
    st.session_state.user = None
if 'page' not in st.session_state:
    st.session_state.page = "login"


def get_headers():
    """Get request headers with auth token"""
    if st.session_state.token:
        return {"Authorization": f"Bearer {st.session_state.token}"}
    return {}


def login(username: str, password: str):
    """Login user"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/auth/login",
            data={"username": username, "password": password}
        )
        if response.status_code == 200:
            data = response.json()
            st.session_state.token = data["access_token"]
            # Get user info
            user_response = requests.get(
                f"{API_BASE_URL}/users/me",
                headers=get_headers()
            )
            if user_response.status_code == 200:
                st.session_state.user = user_response.json()
                st.session_state.page = "dashboard"
                return True
        return False
    except Exception as e:
        st.error(f"Login error: {e}")
        return False


def logout():
    """Logout user"""
    st.session_state.token = None
    st.session_state.user = None
    st.session_state.page = "login"


def register(email: str, username: str, password: str, full_name: str):
    """Register new user"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/auth/register",
            json={
                "email": email,
                "username": username,
                "password": password,
                "full_name": full_name
            }
        )
        return response.status_code == 201
    except Exception as e:
        st.error(f"Registration error: {e}")
        return False


def show_login_page():
    """Display login/register page"""
    st.title("🌱 Smart Agricultural Platform")
    
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        st.subheader("Login")
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Login")
            
            if submit:
                if login(username, password):
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid credentials")
        
        # Show demo credentials
        st.info("**Demo Credentials:**\n- Username: `admin` Password: `admin123`\n- Username: `demo` Password: `demo123`")
    
    with tab2:
        st.subheader("Register")
        with st.form("register_form"):
            email = st.text_input("Email")
            username = st.text_input("Username")
            full_name = st.text_input("Full Name")
            password = st.text_input("Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")
            submit = st.form_submit_button("Register")
            
            if submit:
                if password != confirm_password:
                    st.error("Passwords don't match")
                elif register(email, username, password, full_name):
                    st.success("Registration successful! Please login.")
                else:
                    st.error("Registration failed")


def show_dashboard():
    """Display dashboard"""
    st.title("📊 Dashboard")
    
    try:
        response = requests.get(
            f"{API_BASE_URL}/analytics/dashboard",
            headers=get_headers()
        )
        
        if response.status_code == 200:
            data = response.json()
            
            # Metrics row
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total Sensors", data["total_sensors"])
            with col2:
                st.metric("Active Sensors", data["active_sensors"])
            with col3:
                st.metric("Total Crops", data["total_crops"])
            with col4:
                st.metric("Unread Alerts", data["unread_alerts"])
            
            # Recent sensor data
            st.subheader("📈 Recent Sensor Readings")
            if data["recent_sensor_data"]:
                df = pd.DataFrame(data["recent_sensor_data"])
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                
                fig = px.line(
                    df,
                    x='timestamp',
                    y='value',
                    color='sensor_id',
                    title='Sensor Data Over Time'
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No sensor data available")
            
            # Recent alerts
            st.subheader("🔔 Recent Alerts")
            if data["recent_alerts"]:
                for alert in data["recent_alerts"]:
                    severity_color = {
                        "low": "🟢",
                        "medium": "🟡",
                        "high": "🟠",
                        "critical": "🔴"
                    }.get(alert["severity"], "⚪")
                    
                    with st.expander(f"{severity_color} {alert['title']}"):
                        st.write(alert["message"])
                        st.caption(f"Created: {alert['created_at']}")
            else:
                st.info("No recent alerts")
                
        else:
            st.error("Failed to load dashboard data")
    
    except Exception as e:
        st.error(f"Error: {e}")


def show_sensors():
    """Display sensors management"""
    st.title("📡 Sensors")
    
    tab1, tab2 = st.tabs(["View Sensors", "Add Sensor"])
    
    with tab1:
        try:
            response = requests.get(
                f"{API_BASE_URL}/sensors/",
                headers=get_headers()
            )
            
            if response.status_code == 200:
                sensors = response.json()
                
                if sensors:
                    for sensor in sensors:
                        with st.expander(f"{sensor['name']} - {sensor['type']}"):
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.write(f"**Location:** {sensor['location']}")
                            with col2:
                                st.write(f"**Status:** {sensor['status']}")
                            with col3:
                                st.write(f"**ID:** {sensor['id']}")
                            
                            # Get sensor data
                            data_response = requests.get(
                                f"{API_BASE_URL}/sensors/{sensor['id']}/data",
                                headers=get_headers()
                            )
                            
                            if data_response.status_code == 200:
                                sensor_data = data_response.json()
                                if sensor_data:
                                    df = pd.DataFrame(sensor_data)
                                    df['timestamp'] = pd.to_datetime(df['timestamp'])
                                    
                                    fig = go.Figure()
                                    fig.add_trace(go.Scatter(
                                        x=df['timestamp'],
                                        y=df['value'],
                                        mode='lines+markers',
                                        name=sensor['name']
                                    ))
                                    fig.update_layout(
                                        title=f"{sensor['name']} Data",
                                        xaxis_title="Time",
                                        yaxis_title=f"Value ({sensor_data[0].get('unit', '')})"
                                    )
                                    st.plotly_chart(fig, use_container_width=True)
                                else:
                                    st.info("No data available for this sensor")
                else:
                    st.info("No sensors configured")
        except Exception as e:
            st.error(f"Error: {e}")
    
    with tab2:
        st.subheader("Add New Sensor")
        with st.form("add_sensor"):
            name = st.text_input("Sensor Name")
            sensor_type = st.selectbox(
                "Sensor Type",
                ["temperature", "humidity", "soil_moisture", "ph", "light"]
            )
            location = st.text_input("Location")
            submit = st.form_submit_button("Add Sensor")
            
            if submit:
                try:
                    response = requests.post(
                        f"{API_BASE_URL}/sensors/",
                        headers=get_headers(),
                        json={
                            "name": name,
                            "type": sensor_type,
                            "location": location
                        }
                    )
                    if response.status_code == 201:
                        st.success("Sensor added successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to add sensor")
                except Exception as e:
                    st.error(f"Error: {e}")


def show_crops():
    """Display crops management"""
    st.title("🌾 Crops")
    
    tab1, tab2 = st.tabs(["View Crops", "Add Crop"])
    
    with tab1:
        try:
            response = requests.get(
                f"{API_BASE_URL}/crops/",
                headers=get_headers()
            )
            
            if response.status_code == 200:
                crops = response.json()
                
                if crops:
                    for crop in crops:
                        with st.expander(f"{crop['name']} - {crop['variety']}"):
                            col1, col2, col3, col4 = st.columns(4)
                            with col1:
                                st.write(f"**Status:** {crop['status']}")
                            with col2:
                                st.write(f"**Area:** {crop['area']} hectares")
                            with col3:
                                if crop['planting_date']:
                                    st.write(f"**Planted:** {crop['planting_date'][:10]}")
                            with col4:
                                if crop['expected_harvest_date']:
                                    st.write(f"**Harvest:** {crop['expected_harvest_date'][:10]}")
                            
                            if crop['notes']:
                                st.write(f"**Notes:** {crop['notes']}")
                else:
                    st.info("No crops configured")
        except Exception as e:
            st.error(f"Error: {e}")
    
    with tab2:
        st.subheader("Add New Crop")
        with st.form("add_crop"):
            name = st.text_input("Crop Name")
            variety = st.text_input("Variety")
            area = st.number_input("Area (hectares)", min_value=0.0, step=0.1)
            planting_date = st.date_input("Planting Date")
            expected_harvest = st.date_input("Expected Harvest Date")
            notes = st.text_area("Notes")
            submit = st.form_submit_button("Add Crop")
            
            if submit:
                try:
                    response = requests.post(
                        f"{API_BASE_URL}/crops/",
                        headers=get_headers(),
                        json={
                            "name": name,
                            "variety": variety,
                            "area": area,
                            "planting_date": planting_date.isoformat(),
                            "expected_harvest_date": expected_harvest.isoformat(),
                            "notes": notes
                        }
                    )
                    if response.status_code == 201:
                        st.success("Crop added successfully!")
                        st.rerun()
                    else:
                        st.error("Failed to add crop")
                except Exception as e:
                    st.error(f"Error: {e}")


def show_irrigation():
    """Display irrigation management"""
    st.title("💧 Irrigation")
    
    tab1, tab2 = st.tabs(["Schedules", "Add Schedule"])
    
    with tab1:
        try:
            response = requests.get(
                f"{API_BASE_URL}/irrigation/schedules",
                headers=get_headers()
            )
            
            if response.status_code == 200:
                schedules = response.json()
                
                if schedules:
                    for schedule in schedules:
                        status = "✅ Active" if schedule['is_active'] else "⏸️ Inactive"
                        with st.expander(f"{schedule['name']} - {status}"):
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.write(f"**Type:** {schedule['schedule_type']}")
                            with col2:
                                st.write(f"**Duration:** {schedule['duration_minutes']} minutes")
                            with col3:
                                st.write(f"**Start Time:** {schedule['start_time']}")
                            
                            st.write(f"**Days:** {schedule['days']}")
                            if schedule['water_amount']:
                                st.write(f"**Water Amount:** {schedule['water_amount']} liters")
                else:
                    st.info("No irrigation schedules configured")
        except Exception as e:
            st.error(f"Error: {e}")
    
    with tab2:
        st.subheader("Add Irrigation Schedule")
        
        # Get crops first
        try:
            crops_response = requests.get(
                f"{API_BASE_URL}/crops/",
                headers=get_headers()
            )
            
            if crops_response.status_code == 200:
                crops = crops_response.json()
                
                if crops:
                    with st.form("add_schedule"):
                        crop_options = {f"{c['name']} (ID: {c['id']})": c['id'] for c in crops}
                        selected_crop = st.selectbox("Crop", list(crop_options.keys()))
                        
                        name = st.text_input("Schedule Name")
                        schedule_type = st.selectbox("Type", ["daily", "weekly", "custom"])
                        duration = st.number_input("Duration (minutes)", min_value=1, value=30)
                        water_amount = st.number_input("Water Amount (liters)", min_value=0.0, value=100.0)
                        start_time = st.time_input("Start Time")
                        days = st.text_input("Days (e.g., Mon,Wed,Fri or Daily)")
                        
                        submit = st.form_submit_button("Add Schedule")
                        
                        if submit:
                            try:
                                response = requests.post(
                                    f"{API_BASE_URL}/irrigation/schedules",
                                    headers=get_headers(),
                                    json={
                                        "crop_id": crop_options[selected_crop],
                                        "name": name,
                                        "schedule_type": schedule_type,
                                        "duration_minutes": duration,
                                        "water_amount": water_amount,
                                        "start_time": start_time.strftime("%H:%M"),
                                        "days": days
                                    }
                                )
                                if response.status_code == 201:
                                    st.success("Schedule added successfully!")
                                    st.rerun()
                                else:
                                    st.error("Failed to add schedule")
                            except Exception as e:
                                st.error(f"Error: {e}")
                else:
                    st.warning("Please add crops first before creating irrigation schedules")
        except Exception as e:
            st.error(f"Error: {e}")


def show_alerts():
    """Display alerts"""
    st.title("🔔 Alerts")
    
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("Mark All Read"):
            try:
                requests.post(
                    f"{API_BASE_URL}/alerts/mark-all-read",
                    headers=get_headers()
                )
                st.success("All alerts marked as read")
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
    
    try:
        response = requests.get(
            f"{API_BASE_URL}/alerts/",
            headers=get_headers()
        )
        
        if response.status_code == 200:
            alerts = response.json()
            
            if alerts:
                for alert in alerts:
                    severity_icon = {
                        "low": "🟢",
                        "medium": "🟡",
                        "high": "🟠",
                        "critical": "🔴"
                    }.get(alert["severity"], "⚪")
                    
                    read_status = "" if alert["is_read"] else "**[NEW]** "
                    
                    with st.expander(f"{severity_icon} {read_status}{alert['title']}"):
                        st.write(alert["message"])
                        st.caption(f"Source: {alert['source']} | Created: {alert['created_at'][:19]}")
                        
                        if not alert["is_read"]:
                            if st.button("Mark as Read", key=f"read_{alert['id']}"):
                                try:
                                    requests.put(
                                        f"{API_BASE_URL}/alerts/{alert['id']}",
                                        headers=get_headers(),
                                        json={"is_read": True}
                                    )
                                    st.rerun()
                                except Exception as e:
                                    st.error(f"Error: {e}")
            else:
                st.info("No alerts")
    except Exception as e:
        st.error(f"Error: {e}")


def show_weather():
    """Display weather information"""
    st.title("🌤️ Weather")
    
    location = st.text_input("Enter location", value="default")
    
    if st.button("Get Weather"):
        try:
            response = requests.get(
                f"{API_BASE_URL}/weather/current/{location}",
                headers=get_headers()
            )
            
            if response.status_code == 200:
                weather = response.json()
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Temperature", f"{weather['temperature']}°C")
                with col2:
                    st.metric("Humidity", f"{weather['humidity']}%")
                with col3:
                    st.metric("Wind Speed", f"{weather['wind_speed']} m/s")
                with col4:
                    st.metric("Precipitation", f"{weather['precipitation']} mm")
                
                st.info(f"Conditions: {weather['conditions']}")
            else:
                st.error("Failed to get weather data")
        except Exception as e:
            st.error(f"Error: {e}")


def show_recommendations():
    """Display decision support recommendations"""
    st.title("🧠 Decision Support & Recommendations")
    
    tab1, tab2, tab3 = st.tabs(["Irrigation Recommendation", "Fertilization Advice", "Optimal Schedules"])
    
    with tab1:
        st.subheader("Irrigation Recommendation")
        st.write("Get irrigation recommendations based on current sensor readings")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            soil_moisture = st.number_input("Soil Moisture (%)", min_value=0.0, max_value=100.0, value=55.0, step=1.0)
        with col2:
            temperature = st.number_input("Temperature (°C)", min_value=-20.0, max_value=50.0, value=25.0, step=0.5)
        with col3:
            humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=60.0, step=1.0)
        
        if st.button("Get Irrigation Recommendation", use_container_width=True):
            try:
                response = requests.post(
                    f"{API_BASE_URL}/analytics/recommendations/irrigation",
                    headers=get_headers(),
                    params={
                        "soil_moisture": soil_moisture,
                        "temperature": temperature,
                        "humidity": humidity
                    }
                )
                
                if response.status_code == 200:
                    rec = response.json()
                    
                    # Display action with color coding
                    action_colors = {
                        "irrigate_now": "🔴",
                        "irrigate_soon": "🟡",
                        "monitor": "🟢",
                        "stop_irrigation": "🔵"
                    }
                    action_icon = action_colors.get(rec['action'], "⚪")
                    
                    st.success(f"{action_icon} **Action**: {rec['action'].replace('_', ' ').title()}")
                    st.info(f"**Urgency**: {rec['urgency'].title()}")
                    
                    if rec['water_amount_liters'] > 0:
                        st.metric("Recommended Water Amount", f"{rec['water_amount_liters']} liters")
                    
                    st.write("**Recommendations:**")
                    for r in rec['recommendations']:
                        st.write(f"• {r}")
                    
                    st.caption(rec['explanation'])
                else:
                    st.error("Failed to get recommendation")
            except Exception as e:
                st.error(f"Error: {e}")
    
    with tab2:
        st.subheader("Fertilization Advice")
        st.write("Get fertilization recommendations for your crops")
        
        col1, col2 = st.columns(2)
        with col1:
            soil_ph = st.number_input("Soil pH", min_value=4.0, max_value=9.0, value=7.0, step=0.1)
        with col2:
            crop_type = st.selectbox("Crop Type", ["Wheat", "Corn", "Tomatoes", "General"])
        
        if st.button("Get Fertilization Advice", use_container_width=True):
            try:
                response = requests.post(
                    f"{API_BASE_URL}/analytics/recommendations/fertilization",
                    headers=get_headers(),
                    params={
                        "soil_ph": soil_ph,
                        "crop_type": crop_type
                    }
                )
                
                if response.status_code == 200:
                    rec = response.json()
                    
                    if rec['fertilizer_type']:
                        st.success(f"**Recommended Fertilizer**: {rec['fertilizer_type'].replace('_', ' ').title()}")
                        st.metric("Amount per Hectare", f"{rec['amount_kg_per_hectare']} kg")
                    
                    st.write("**Recommendations:**")
                    for r in rec['recommendations']:
                        st.write(f"• {r}")
                    
                    st.caption(rec['explanation'])
                else:
                    st.error("Failed to get recommendation")
            except Exception as e:
                st.error(f"Error: {e}")
    
    with tab3:
        st.subheader("Optimal Irrigation Schedules")
        st.write("Get recommended irrigation schedules based on crop and season")
        
        col1, col2 = st.columns(2)
        with col1:
            crop_for_schedule = st.selectbox("Select Crop", ["wheat", "corn", "tomatoes"], key="schedule_crop")
        with col2:
            season = st.selectbox("Season", ["summer", "winter"])
        
        if st.button("Get Optimal Schedule", use_container_width=True):
            try:
                response = requests.get(
                    f"{API_BASE_URL}/analytics/recommendations/schedule/{crop_for_schedule}",
                    headers=get_headers(),
                    params={"season": season}
                )
                
                if response.status_code == 200:
                    rec = response.json()
                    schedule = rec['recommended_schedule']
                    
                    st.success(f"**Optimal Schedule for {rec['crop_type'].title()} in {rec['season'].title()}**")
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Frequency", schedule['frequency'].replace('_', ' ').title())
                    with col2:
                        st.metric("Duration", f"{schedule['duration_minutes']} minutes")
                    with col3:
                        st.metric("Start Time", schedule['time'])
                    
                    st.info(rec['explanation'])
                else:
                    st.error("Failed to get schedule")
            except Exception as e:
                st.error(f"Error: {e}")


def main():
    """Main application"""
    # Check if logged in
    if not st.session_state.token:
        show_login_page()
        return
    
    # Sidebar navigation
    with st.sidebar:
        st.title("🌱 Smart Agri")
        
        if st.session_state.user:
            st.write(f"**Welcome, {st.session_state.user['username']}!**")
            st.write(f"Role: {st.session_state.user['role']}")
        
        st.divider()
        
        menu = {
            "📊 Dashboard": "dashboard",
            "📡 Sensors": "sensors",
            "🌾 Crops": "crops",
            "💧 Irrigation": "irrigation",
            "🧠 Recommendations": "recommendations",
            "🔔 Alerts": "alerts",
            "🌤️ Weather": "weather"
        }
        
        for label, page in menu.items():
            if st.button(label, use_container_width=True):
                st.session_state.page = page
                st.rerun()
        
        st.divider()
        
        if st.button("🚪 Logout", use_container_width=True):
            logout()
            st.rerun()
    
    # Display selected page
    page = st.session_state.page
    
    if page == "dashboard":
        show_dashboard()
    elif page == "sensors":
        show_sensors()
    elif page == "crops":
        show_crops()
    elif page == "irrigation":
        show_irrigation()
    elif page == "recommendations":
        show_recommendations()
    elif page == "alerts":
        show_alerts()
    elif page == "weather":
        show_weather()


if __name__ == "__main__":
    main()
