const mongoose = require('mongoose');

const cropSchema = new mongoose.Schema({
  userId: {
    type: mongoose.Schema.Types.ObjectId,
    ref: 'User',
    required: true
  },
  name: {
    type: String,
    required: [true, 'Please provide a crop name'],
    trim: true
  },
  cropType: {
    type: String,
    required: true,
    enum: ['vegetables', 'fruits', 'grains', 'legumes', 'herbs', 'other']
  },
  variety: String,
  field: {
    name: String,
    area: {
      value: Number,
      unit: {
        type: String,
        enum: ['hectares', 'acres', 'square meters'],
        default: 'hectares'
      }
    },
    location: {
      type: {
        type: String,
        enum: ['Point', 'Polygon'],
        default: 'Point'
      },
      coordinates: {
        type: mongoose.Schema.Types.Mixed,
        required: true
      }
    }
  },
  plantingDate: {
    type: Date,
    required: true
  },
  expectedHarvestDate: Date,
  actualHarvestDate: Date,
  growthStage: {
    type: String,
    enum: ['seedling', 'vegetative', 'flowering', 'fruiting', 'maturity', 'harvested'],
    default: 'seedling'
  },
  health: {
    status: {
      type: String,
      enum: ['excellent', 'good', 'fair', 'poor', 'critical'],
      default: 'good'
    },
    diseases: [{
      name: String,
      severity: {
        type: String,
        enum: ['low', 'medium', 'high']
      },
      detectedDate: Date,
      treatment: String
    }],
    pests: [{
      name: String,
      severity: {
        type: String,
        enum: ['low', 'medium', 'high']
      },
      detectedDate: Date,
      treatment: String
    }]
  },
  irrigation: {
    method: {
      type: String,
      enum: ['drip', 'sprinkler', 'flood', 'manual']
    },
    schedule: String,
    waterRequirement: {
      value: Number,
      unit: String
    }
  },
  fertilization: [{
    type: String,
    amount: Number,
    unit: String,
    applicationDate: Date,
    notes: String
  }],
  yield: {
    expected: {
      value: Number,
      unit: String
    },
    actual: {
      value: Number,
      unit: String
    }
  },
  images: [String],
  notes: String,
  status: {
    type: String,
    enum: ['active', 'harvested', 'failed'],
    default: 'active'
  }
}, {
  timestamps: true
});

// Index for geospatial queries
cropSchema.index({ 'field.location': '2dsphere' });
cropSchema.index({ userId: 1, status: 1 });
cropSchema.index({ plantingDate: 1 });

module.exports = mongoose.model('Crop', cropSchema);
