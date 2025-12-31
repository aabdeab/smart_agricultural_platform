const mongoose = require('mongoose');

const irrigationSchema = new mongoose.Schema({
  userId: {
    type: mongoose.Schema.Types.ObjectId,
    ref: 'User',
    required: true
  },
  zoneId: {
    type: String,
    required: true
  },
  zoneName: {
    type: String,
    required: true
  },
  cropId: {
    type: mongoose.Schema.Types.ObjectId,
    ref: 'Crop'
  },
  schedule: {
    type: String,
    enum: ['manual', 'scheduled', 'automatic'],
    default: 'scheduled'
  },
  scheduledTimes: [{
    time: String, // HH:MM format
    duration: Number, // in minutes
    daysOfWeek: [Number] // 0-6, 0 is Sunday
  }],
  sensorBased: {
    enabled: {
      type: Boolean,
      default: false
    },
    sensorId: {
      type: mongoose.Schema.Types.ObjectId,
      ref: 'Sensor'
    },
    thresholds: {
      start: Number,
      stop: Number
    }
  },
  controller: {
    deviceId: String,
    type: String,
    status: {
      type: String,
      enum: ['online', 'offline', 'error'],
      default: 'online'
    }
  },
  currentStatus: {
    isActive: {
      type: Boolean,
      default: false
    },
    startTime: Date,
    estimatedEndTime: Date
  },
  waterUsage: {
    current: {
      value: Number,
      unit: {
        type: String,
        default: 'liters'
      }
    },
    total: {
      value: Number,
      unit: {
        type: String,
        default: 'liters'
      }
    }
  },
  isActive: {
    type: Boolean,
    default: true
  }
}, {
  timestamps: true
});

irrigationSchema.index({ userId: 1 });
irrigationSchema.index({ zoneId: 1 });
irrigationSchema.index({ cropId: 1 });

module.exports = mongoose.model('Irrigation', irrigationSchema);
