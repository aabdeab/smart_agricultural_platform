const mongoose = require('mongoose');

const alertSchema = new mongoose.Schema({
  userId: {
    type: mongoose.Schema.Types.ObjectId,
    ref: 'User',
    required: true
  },
  type: {
    type: String,
    required: true,
    enum: ['sensor', 'weather', 'irrigation', 'crop', 'system']
  },
  severity: {
    type: String,
    enum: ['info', 'warning', 'critical'],
    default: 'info'
  },
  title: {
    type: String,
    required: true
  },
  message: {
    type: String,
    required: true
  },
  source: {
    type: String,
    ref: String // Can be 'Sensor', 'Crop', 'Irrigation', etc.
  },
  sourceId: mongoose.Schema.Types.ObjectId,
  data: mongoose.Schema.Types.Mixed,
  isRead: {
    type: Boolean,
    default: false
  },
  isResolved: {
    type: Boolean,
    default: false
  },
  resolvedAt: Date,
  resolvedBy: {
    type: mongoose.Schema.Types.ObjectId,
    ref: 'User'
  },
  actions: [{
    label: String,
    action: String,
    performed: Boolean,
    performedAt: Date
  }]
}, {
  timestamps: true
});

alertSchema.index({ userId: 1, isRead: 1, createdAt: -1 });
alertSchema.index({ severity: 1, isResolved: 1 });

module.exports = mongoose.model('Alert', alertSchema);
