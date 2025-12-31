# Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Start the Backend
```bash
python -m backend.main
```
Backend will run at: http://localhost:8000

### Step 3: Start the Frontend (in a new terminal)
```bash
streamlit run frontend/app.py
```
Frontend will run at: http://localhost:8501

### Step 4: Login
Use these demo credentials:
- Username: `admin`
- Password: `admin123`

## 📋 Commands Summary

| Action | Command |
|--------|---------|
| Install dependencies | `pip install -r requirements.txt` |
| Start backend | `python -m backend.main` |
| Start frontend | `streamlit run frontend/app.py` |
| View API docs | Navigate to http://localhost:8000/docs |
| Reset database | Delete `smart_agriculture.db` file |

## 🔑 API Configuration (Optional)

To enable weather data from external API:

1. Edit `.env` file
2. Add your Weather API key (from openweathermap.org):
   ```
   WEATHER_API_KEY=your-key-here
   ```
3. Restart backend

The system works perfectly without external API keys!

## 📁 Project Structure

```
SmartPlateform/
├── backend/          # FastAPI backend
├── frontend/         # Streamlit frontend  
├── requirements.txt  # Dependencies
├── .env             # Configuration
└── README.md        # Full documentation
```

## 🎯 Features

✅ User authentication
✅ Sensor monitoring
✅ Crop management
✅ Irrigation scheduling
✅ Weather data
✅ Real-time alerts
✅ Analytics dashboard
✅ AI assistant

## 🆘 Troubleshooting

**Port already in use?**
- Backend: Change `BACKEND_PORT` in `.env`
- Frontend: Use `streamlit run frontend/app.py --server.port 8502`

**Database errors?**
- Delete `smart_agriculture.db` and restart backend

**Can't connect?**
- Ensure backend is running first
- Check firewall settings

## 📚 More Information

See [README.md](README.md) for complete documentation.
