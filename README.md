# Smart Agricultural Platform

A comprehensive agricultural monitoring and decision support system built with FastAPI (Python backend) and Streamlit (frontend).

## Technology Stack

- **Backend**: Python + FastAPI
- **Frontend**: Streamlit
- **Database**: SQLite
- **Development Tool**: GitHub Copilot (for vibe coding)

## Features

### Core Features
- 🔐 User authentication and authorization
- 📡 Sensor monitoring and data collection (soil moisture, temperature, humidity)
- 🌾 Crop management and tracking
- 💧 Irrigation scheduling and automation
- 🌤️ Weather data integration
- 🔔 Real-time alerts and notifications
- 📊 Analytics and dashboard
- 🧠 **Decision Logic Engine** for irrigation and fertilization recommendations

### Decision Support System
The platform includes an intelligent decision engine that provides:
- **Irrigation Recommendations**: Based on soil moisture, temperature, and humidity
- **Fertilization Suggestions**: Based on soil pH and crop type
- **Alert Generation**: Automatic detection of drought risk, overwatering, extreme temperatures
- **Optimal Scheduling**: Season and crop-specific irrigation schedules
- **Explainable Logic**: All recommendations include clear explanations

## Project Structure

```
SmartPlateform/
├── backend/
│   ├── main.py                 # FastAPI application entry point
│   ├── database/
│   │   ├── base.py            # Database configuration
│   │   ├── models.py          # SQLAlchemy models
│   │   └── init_db.py         # Database initialization
│   ├── auth/
│   │   └── security.py        # Authentication & JWT handling
│   ├── routes/
│   │   ├── auth.py            # Authentication routes
│   │   ├── users.py           # User management
│   │   ├── sensors.py         # Sensor management
│   │   ├── crops.py           # Crop management
│   │   ├── irrigation.py      # Irrigation schedules
│   │   ├── weather.py         # Weather data
│   │   ├── alerts.py          # Alerts/notifications
│   │   └── analytics.py       # Analytics & recommendations
│   ├── schemas/
│   │   └── schemas.py         # Pydantic models
│   ├── middleware/
│   │   └── error_handler.py   # Error handling middleware
│   └── decision_logic.py      # Decision engine for recommendations
├── frontend/
│   └── app.py                 # Streamlit application
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables
├── .env.example              # Environment template
└── README.md                 # This file
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd d:\SmartPlateform
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   - The `.env` file is already created with default values
   - Update if you have a Weather API key (optional):
     ```
     WEATHER_API_KEY=your-weather-api-key-here
     ```
   - Note: The system works perfectly without external API keys

5. **Initialize the database**
   The database will be automatically created when you first run the backend.

## Running the Application

### Start Backend Server

Open a terminal and run:
```bash
python -m backend.main
```

The backend API will be available at: http://localhost:8000

API documentation (Swagger UI): http://localhost:8000/docs

### Start Frontend Application

Open a **new terminal** and run:
```bash
streamlit run frontend/app.py
```

The frontend will be available at: http://localhost:8501

## Default Credentials

The system comes with pre-configured demo users:

- **Admin Account**
  - Username: `admin`
  - Password: `admin123`
  - Role: Administrator

- **Demo Account**
  - Username: `demo`
  - Password: `demo123`
  - Role: User

## AI Assistant Configuration

TheDecision Logic Engine

The platform includes a sophisticated decision engine that provides actionable recommendations:

### Irrigation Recommendations
- **Input**: Soil moisture, temperature, humidity
- **Output**: Action (irrigate_now, irrigate_soon, monitor, stop_irrigation)
- **Includes**: Water amount, urgency level, detailed explanations

### Fertilization Recommendations
- **Input**: Soil pH, crop type
- **Output**: Fertilizer type, amount per hectare
- **Crop-specific**: Tailored for wheat, corn, tomatoes, and more

### Alert System
- Automatic monitoring of sensor thresholds
- Critical alerts for drought risk and extreme temperatures
- Warnings for overwatering and humidity issues

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get token

### Sensors
- `GET /api/sensors/` - List sensors
- `POST /api/sensors/` - Create sensor
- `GET /api/sensors/{id}` - Get sensor details
- `POST /api/sensors/{id}/data` - Add sensor data
- `GET /api/sensors/{id}/data` - Get sensor readings

### Crops
- `GET /api/crops/` - List crops
- `POST /api/crops/` - Create crop
- `PUT /api/crops/{id}` - Update crop
- `DELETE /api/crops/{id}` - Delete crop

### Irrigation
- `GET /api/irrigation/schedules` - List schedules
- `POST /api/irrigation/schedules` - Create schedule
- `GET /api/irrigation/logs` - View irrigation logs

### Weather
- `GET /api/weather/current/{location}` - Get current weather
- `GET /api/weather/` - Get weather history

### Alerts
- `GET /api/alerts/` - List alerts
- `POST /api/alerts/` - Create alert
- `PUT /api/alerts/{id}` - Update alert
- `POST /api/alerts/mark-all-read` - Mark all as read

### Analytics
- `GET /api/analytics/dashboard` - Dashboard statistics
- `GET /api/analytics/sensor-statistics/{id}` - Sensor stats

### AI Assistant
- `POST /api/analytics/recommendations/irrigation` - Get irrigation recommendation
- `POST /api/analytics/recommendations/fertilization` - Get fertilization recommendation
- `GET /api/analytics/recommendations/schedule/{crop_type}` - Get optimal schedule

The SQLite database includes the following tables:

- **users** - User accounts and authentication
- **sensors** - IoT sensor definitions
- **sensor_data** - Time-series sensor readings
- **crops** - Crop information and lifecycle
- **irrigation_schedules** - Automated irrigation plans
- **irrigation_logs** - Irrigation execution history
- **weather** - Weather data and forecasts
- **alerts** - System alerts and notifications
- **ai_conversations** - AI assistant chat history
## Development

### Adding New Features

1. **Backend (API)**
   - Add new routes in `backend/routes/`
   - Define schemas in `backend/schemas/schemas.py`
   - Add database models in `backend/database/models.py`

2. **Frontend (UI)**
   - Add new pages/sections in `frontend/app.py`
   - Create visualization components using Plotly
   - Add forms for data input using Streamlit

### Testing

Access the API documentation at http://localhost:8000/docs to test endpoints interactively.

## Troubleshooting

### Backend won't start
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check if port 8000 is available
- Verify `.env` file exists

### Frontend can't connect to backend
- Ensure backend is running on http://localhost:8000
- Check `API_BASE_URL` in `frontend/app.py`
- Verify CORS settings in backend

### AI Assistant not working
- Chlete `smart_agriculture.db` to reset database
- Restart backend to reinitialize

## Security Notes

- Change `SECRET_KEY` in `.env` for production
- Use strong passwords for user accounts
- Never commit `.env` file with real API keys
- Use HTTPS in production environments
- Implement rate limiting for production

## Future Enhancements

- Mobile application (React Native/Flutter)
- Real-time sensor data streaming (WebSocket)
- Advanced machine learning predictions
- Integration with more weather APIs
- Automated irrigation control via IoT
- Multi-language support
- Email/SMS notifications
- Data export and reporting for crop yields
- Integration with more weather APIs
- Automated irrigation control via IoT devices
- Multi-language support
- Email/SMS notifications
- Data export and reporting
- Satellite imagery integration

## Lab Context

This project was developed as part of a **Vibe Coding Laboratory** exercise for Software Engineering education. The development process emphasized:
- **Prompt Engineering**: Designing effective prompts for AI-assisted development
- **Critical Evaluation**: Reviewing and refactoring AI-generated code
- **Architectural Reasoning**: Making sound design decisions
- **Code Quality**: Transforming prototypes into production-ready code

**Development Tool**: GitHub Copilot was used as the primary AI assistant for collaborative software development.
## Support

For issues or questions:
1. Check the API documentation at `/docs`
2. Review this README
3. Check backend logs in terminal
4. Verify environment configuration

## Contributing

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

---

**Built with ❤️ using Python, FastAPI, and Streamlit**
