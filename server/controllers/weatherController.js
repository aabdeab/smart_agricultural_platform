const axios = require('axios');
const Weather = require('../models/Weather');

// @desc    Get current weather
// @route   GET /api/weather/current
// @access  Private
exports.getCurrentWeather = async (req, res) => {
  try {
    const { lat, lon } = req.query;

    if (!lat || !lon) {
      return res.status(400).json({
        success: false,
        message: 'Please provide latitude and longitude'
      });
    }

    // Check if we have recent weather data (within last hour)
    const recentWeather = await Weather.findOne({
      userId: req.user.id,
      'location.coordinates': [parseFloat(lon), parseFloat(lat)],
      timestamp: { $gte: new Date(Date.now() - 3600000) }
    }).sort('-timestamp');

    if (recentWeather) {
      return res.json({
        success: true,
        data: recentWeather.current,
        cached: true
      });
    }

    // Fetch from weather API if API key is configured
    if (!process.env.WEATHER_API_KEY || process.env.WEATHER_API_KEY === 'your_openweathermap_api_key') {
      // Return mock data if API key is not configured
      const mockData = {
        temperature: 25 + Math.random() * 10,
        feelsLike: 23 + Math.random() * 10,
        humidity: 60 + Math.random() * 20,
        pressure: 1010 + Math.random() * 20,
        windSpeed: 5 + Math.random() * 10,
        windDirection: Math.random() * 360,
        cloudiness: Math.random() * 100,
        visibility: 10000,
        uvIndex: Math.random() * 11,
        description: 'Clear sky',
        icon: '01d'
      };

      return res.json({
        success: true,
        data: mockData,
        mock: true,
        message: 'Weather API key not configured. Using mock data.'
      });
    }

    const response = await axios.get(
      `https://api.openweathermap.org/data/2.5/weather`,
      {
        params: {
          lat,
          lon,
          appid: process.env.WEATHER_API_KEY,
          units: 'metric'
        }
      }
    );

    const weatherData = {
      temperature: response.data.main.temp,
      feelsLike: response.data.main.feels_like,
      humidity: response.data.main.humidity,
      pressure: response.data.main.pressure,
      windSpeed: response.data.wind.speed,
      windDirection: response.data.wind.deg,
      cloudiness: response.data.clouds.all,
      visibility: response.data.visibility,
      description: response.data.weather[0].description,
      icon: response.data.weather[0].icon
    };

    // Save to database
    await Weather.create({
      userId: req.user.id,
      location: {
        coordinates: [parseFloat(lon), parseFloat(lat)],
        city: response.data.name,
        country: response.data.sys.country
      },
      current: weatherData
    });

    res.json({
      success: true,
      data: weatherData
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get weather forecast
// @route   GET /api/weather/forecast
// @access  Private
exports.getForecast = async (req, res) => {
  try {
    const { lat, lon, days = 5 } = req.query;

    if (!lat || !lon) {
      return res.status(400).json({
        success: false,
        message: 'Please provide latitude and longitude'
      });
    }

    if (!process.env.WEATHER_API_KEY || process.env.WEATHER_API_KEY === 'your_openweathermap_api_key') {
      // Return mock forecast data
      const mockForecast = Array.from({ length: parseInt(days) }, (_, i) => ({
        date: new Date(Date.now() + (i + 1) * 86400000),
        temperature: {
          min: 15 + Math.random() * 5,
          max: 25 + Math.random() * 10,
          avg: 20 + Math.random() * 5
        },
        humidity: 60 + Math.random() * 20,
        precipitation: {
          probability: Math.random() * 100,
          amount: Math.random() * 10
        },
        windSpeed: 5 + Math.random() * 10,
        description: ['Clear', 'Cloudy', 'Rainy', 'Sunny'][Math.floor(Math.random() * 4)],
        icon: '01d'
      }));

      return res.json({
        success: true,
        data: mockForecast,
        mock: true,
        message: 'Weather API key not configured. Using mock data.'
      });
    }

    const response = await axios.get(
      `https://api.openweathermap.org/data/2.5/forecast`,
      {
        params: {
          lat,
          lon,
          appid: process.env.WEATHER_API_KEY,
          units: 'metric',
          cnt: days * 8 // 8 forecasts per day (every 3 hours)
        }
      }
    );

    // Process and group forecast by day
    const forecastByDay = {};
    response.data.list.forEach(item => {
      const date = new Date(item.dt * 1000).toDateString();
      if (!forecastByDay[date]) {
        forecastByDay[date] = [];
      }
      forecastByDay[date].push(item);
    });

    const forecast = Object.entries(forecastByDay).map(([date, items]) => {
      const temps = items.map(i => i.main.temp);
      return {
        date: new Date(date),
        temperature: {
          min: Math.min(...temps),
          max: Math.max(...temps),
          avg: temps.reduce((a, b) => a + b, 0) / temps.length
        },
        humidity: items[0].main.humidity,
        precipitation: {
          probability: items[0].pop * 100,
          amount: items[0].rain?.['3h'] || 0
        },
        windSpeed: items[0].wind.speed,
        description: items[0].weather[0].description,
        icon: items[0].weather[0].icon
      };
    });

    res.json({
      success: true,
      data: forecast
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get weather history
// @route   GET /api/weather/history
// @access  Private
exports.getWeatherHistory = async (req, res) => {
  try {
    const { startDate, endDate, limit = 30 } = req.query;

    const query = { userId: req.user.id };

    if (startDate || endDate) {
      query.timestamp = {};
      if (startDate) query.timestamp.$gte = new Date(startDate);
      if (endDate) query.timestamp.$lte = new Date(endDate);
    }

    const history = await Weather.find(query)
      .sort('-timestamp')
      .limit(parseInt(limit))
      .select('current timestamp location.city');

    res.json({
      success: true,
      count: history.length,
      data: history
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};
