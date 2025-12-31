const Irrigation = require('../models/Irrigation');
const IrrigationLog = require('../models/IrrigationLog');

// @desc    Get all irrigation zones
// @route   GET /api/irrigation
// @access  Private
exports.getIrrigationZones = async (req, res) => {
  try {
    const zones = await Irrigation.find({ userId: req.user.id })
      .populate('cropId', 'name cropType')
      .populate('sensorBased.sensorId', 'name type')
      .sort('zoneName');

    res.json({
      success: true,
      count: zones.length,
      data: zones
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get single irrigation zone
// @route   GET /api/irrigation/:id
// @access  Private
exports.getIrrigationZone = async (req, res) => {
  try {
    const zone = await Irrigation.findOne({
      _id: req.params.id,
      userId: req.user.id
    })
      .populate('cropId', 'name cropType')
      .populate('sensorBased.sensorId', 'name type');

    if (!zone) {
      return res.status(404).json({
        success: false,
        message: 'Irrigation zone not found'
      });
    }

    res.json({
      success: true,
      data: zone
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Create irrigation zone
// @route   POST /api/irrigation
// @access  Private
exports.createIrrigationZone = async (req, res) => {
  try {
    req.body.userId = req.user.id;

    const zone = await Irrigation.create(req.body);

    res.status(201).json({
      success: true,
      data: zone
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Update irrigation zone
// @route   PUT /api/irrigation/:id
// @access  Private
exports.updateIrrigationZone = async (req, res) => {
  try {
    let zone = await Irrigation.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!zone) {
      return res.status(404).json({
        success: false,
        message: 'Irrigation zone not found'
      });
    }

    zone = await Irrigation.findByIdAndUpdate(req.params.id, req.body, {
      new: true,
      runValidators: true
    });

    res.json({
      success: true,
      data: zone
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Delete irrigation zone
// @route   DELETE /api/irrigation/:id
// @access  Private
exports.deleteIrrigationZone = async (req, res) => {
  try {
    const zone = await Irrigation.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!zone) {
      return res.status(404).json({
        success: false,
        message: 'Irrigation zone not found'
      });
    }

    await zone.deleteOne();

    res.json({
      success: true,
      message: 'Irrigation zone deleted successfully'
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Start irrigation
// @route   POST /api/irrigation/:id/start
// @access  Private
exports.startIrrigation = async (req, res) => {
  try {
    const zone = await Irrigation.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!zone) {
      return res.status(404).json({
        success: false,
        message: 'Irrigation zone not found'
      });
    }

    if (zone.currentStatus.isActive) {
      return res.status(400).json({
        success: false,
        message: 'Irrigation is already active for this zone'
      });
    }

    const duration = req.body.duration || 30; // Default 30 minutes

    zone.currentStatus.isActive = true;
    zone.currentStatus.startTime = new Date();
    zone.currentStatus.estimatedEndTime = new Date(Date.now() + duration * 60000);

    await zone.save();

    // Create irrigation log
    await IrrigationLog.create({
      irrigationId: zone._id,
      userId: req.user.id,
      startTime: zone.currentStatus.startTime,
      trigger: req.body.trigger || 'manual'
    });

    // Emit socket event
    const io = req.app.get('io');
    io.to(req.user.id.toString()).emit('irrigation-started', {
      zoneId: zone._id,
      zoneName: zone.zoneName
    });

    res.json({
      success: true,
      message: 'Irrigation started successfully',
      data: zone
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Stop irrigation
// @route   POST /api/irrigation/:id/stop
// @access  Private
exports.stopIrrigation = async (req, res) => {
  try {
    const zone = await Irrigation.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!zone) {
      return res.status(404).json({
        success: false,
        message: 'Irrigation zone not found'
      });
    }

    if (!zone.currentStatus.isActive) {
      return res.status(400).json({
        success: false,
        message: 'Irrigation is not active for this zone'
      });
    }

    const endTime = new Date();
    const duration = Math.floor((endTime - zone.currentStatus.startTime) / 60000);

    // Update irrigation log
    await IrrigationLog.findOneAndUpdate(
      {
        irrigationId: zone._id,
        endTime: null
      },
      {
        endTime,
        duration,
        waterUsed: req.body.waterUsed,
        status: 'completed'
      },
      { sort: { startTime: -1 } }
    );

    zone.currentStatus.isActive = false;
    zone.currentStatus.startTime = null;
    zone.currentStatus.estimatedEndTime = null;

    if (req.body.waterUsed) {
      zone.waterUsage.total.value += req.body.waterUsed.value || 0;
    }

    await zone.save();

    // Emit socket event
    const io = req.app.get('io');
    io.to(req.user.id.toString()).emit('irrigation-stopped', {
      zoneId: zone._id,
      zoneName: zone.zoneName
    });

    res.json({
      success: true,
      message: 'Irrigation stopped successfully',
      data: zone
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get irrigation logs
// @route   GET /api/irrigation/:id/logs
// @access  Private
exports.getIrrigationLogs = async (req, res) => {
  try {
    const zone = await Irrigation.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!zone) {
      return res.status(404).json({
        success: false,
        message: 'Irrigation zone not found'
      });
    }

    const { startDate, endDate, limit = 50 } = req.query;

    const query = { irrigationId: zone._id };

    if (startDate || endDate) {
      query.startTime = {};
      if (startDate) query.startTime.$gte = new Date(startDate);
      if (endDate) query.startTime.$lte = new Date(endDate);
    }

    const logs = await IrrigationLog.find(query)
      .sort('-startTime')
      .limit(parseInt(limit));

    res.json({
      success: true,
      count: logs.length,
      data: logs
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};
