const mongoose = require('mongoose');

const sensorSchema = new mongoose.Schema({
  userId: {
    type: mongoose.Schema.Types.ObjectId,
    ref: 'User',
    required: true
  },
  name: {
    type: String,
    required: [true, 'Please provide a sensor name'],
    trim: true
  },
  type: {
    type: String,
    required: true,
    enum: ['soil_moisture', 'temperature', 'humidity', 'ph', 'light', 'rainfall', 'wind_speed', 'npk']
  },
  deviceId: {
    type: String,
    required: true,
    unique: true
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
    description: String
  },
  status: {
    type: String,
    enum: ['active', 'inactive', 'maintenance', 'error'],
    default: 'active'
  },
  batteryLevel: {
    type: Number,
    min: 0,
    max: 100,
    default: 100
  },
  lastReading: {
    value: Number,
    unit: String,
    timestamp: Date
  },
  calibration: {
    lastCalibrated: Date,
    calibrationData: mongoose.Schema.Types.Mixed
  },
  thresholds: {
    min: Number,
    max: Number,
    criticalMin: Number,
    criticalMax: Number
  },
  alertsEnabled: {
    type: Boolean,
    default: true
  },
  metadata: mongoose.Schema.Types.Mixed
}, {
  timestamps: true
});

// Index for geospatial queries
sensorSchema.index({ location: '2dsphere' });
sensorSchema.index({ userId: 1, type: 1 });
sensorSchema.index({ deviceId: 1 });

module.exports = mongoose.model('Sensor', sensorSchema);
