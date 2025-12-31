const mongoose = require('mongoose');

const irrigationLogSchema = new mongoose.Schema({
  irrigationId: {
    type: mongoose.Schema.Types.ObjectId,
    ref: 'Irrigation',
    required: true
  },
  userId: {
    type: mongoose.Schema.Types.ObjectId,
    ref: 'User',
    required: true
  },
  startTime: {
    type: Date,
    required: true
  },
  endTime: Date,
  duration: Number, // in minutes
  waterUsed: {
    value: Number,
    unit: {
      type: String,
      default: 'liters'
    }
  },
  trigger: {
    type: String,
    enum: ['manual', 'scheduled', 'sensor', 'automatic'],
    required: true
  },
  status: {
    type: String,
    enum: ['completed', 'interrupted', 'failed'],
    default: 'completed'
  },
  notes: String
}, {
  timestamps: true
});

irrigationLogSchema.index({ irrigationId: 1, startTime: -1 });
irrigationLogSchema.index({ userId: 1, startTime: -1 });

module.exports = mongoose.model('IrrigationLog', irrigationLogSchema);
