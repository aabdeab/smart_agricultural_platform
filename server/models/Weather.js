const mongoose = require('mongoose');

const weatherSchema = new mongoose.Schema({
  userId: {
    type: mongoose.Schema.Types.ObjectId,
    ref: 'User'
  },
  location: {
    type: {
      type: String,
      enum: ['Point'],
      default: 'Point'
    },
    coordinates: {
      type: [Number],
      required: true
    },
    city: String,
    country: String
  },
  current: {
    temperature: Number,
    feelsLike: Number,
    humidity: Number,
    pressure: Number,
    windSpeed: Number,
    windDirection: Number,
    cloudiness: Number,
    visibility: Number,
    uvIndex: Number,
    description: String,
    icon: String
  },
  forecast: [{
    date: Date,
    temperature: {
      min: Number,
      max: Number,
      avg: Number
    },
    humidity: Number,
    precipitation: {
      probability: Number,
      amount: Number
    },
    windSpeed: Number,
    description: String,
    icon: String
  }],
  alerts: [{
    event: String,
    severity: String,
    description: String,
    start: Date,
    end: Date
  }],
  timestamp: {
    type: Date,
    default: Date.now
  }
}, {
  timestamps: true
});

weatherSchema.index({ location: '2dsphere' });
weatherSchema.index({ userId: 1 });
weatherSchema.index({ timestamp: -1 });

module.exports = mongoose.model('Weather', weatherSchema);
