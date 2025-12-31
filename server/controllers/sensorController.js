const Sensor = require('../models/Sensor');
const SensorData = require('../models/SensorData');
const Alert = require('../models/Alert');

// @desc    Get all sensors for user
// @route   GET /api/sensors
// @access  Private
exports.getSensors = async (req, res) => {
  try {
    const sensors = await Sensor.find({ userId: req.user.id }).sort('-createdAt');

    res.json({
      success: true,
      count: sensors.length,
      data: sensors
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get single sensor
// @route   GET /api/sensors/:id
// @access  Private
exports.getSensor = async (req, res) => {
  try {
    const sensor = await Sensor.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!sensor) {
      return res.status(404).json({
        success: false,
        message: 'Sensor not found'
      });
    }

    res.json({
      success: true,
      data: sensor
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Create new sensor
// @route   POST /api/sensors
// @access  Private
exports.createSensor = async (req, res) => {
  try {
    req.body.userId = req.user.id;

    const sensor = await Sensor.create(req.body);

    res.status(201).json({
      success: true,
      data: sensor
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Update sensor
// @route   PUT /api/sensors/:id
// @access  Private
exports.updateSensor = async (req, res) => {
  try {
    let sensor = await Sensor.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!sensor) {
      return res.status(404).json({
        success: false,
        message: 'Sensor not found'
      });
    }

    sensor = await Sensor.findByIdAndUpdate(req.params.id, req.body, {
      new: true,
      runValidators: true
    });

    res.json({
      success: true,
      data: sensor
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Delete sensor
// @route   DELETE /api/sensors/:id
// @access  Private
exports.deleteSensor = async (req, res) => {
  try {
    const sensor = await Sensor.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!sensor) {
      return res.status(404).json({
        success: false,
        message: 'Sensor not found'
      });
    }

    await sensor.deleteOne();

    res.json({
      success: true,
      message: 'Sensor deleted successfully'
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Add sensor data reading
// @route   POST /api/sensors/:id/data
// @access  Private
exports.addSensorData = async (req, res) => {
  try {
    const sensor = await Sensor.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!sensor) {
      return res.status(404).json({
        success: false,
        message: 'Sensor not found'
      });
    }

    const sensorData = await SensorData.create({
      sensorId: sensor._id,
      value: req.body.value,
      unit: req.body.unit || sensor.lastReading?.unit || '',
      quality: req.body.quality || 'good',
      metadata: req.body.metadata,
      timestamp: req.body.timestamp || new Date()
    });

    // Update sensor last reading
    sensor.lastReading = {
      value: sensorData.value,
      unit: sensorData.unit,
      timestamp: sensorData.timestamp
    };
    await sensor.save();

    // Check thresholds and create alerts if needed
    if (sensor.alertsEnabled && sensor.thresholds) {
      const value = sensorData.value;
      let alertCreated = false;

      if (sensor.thresholds.criticalMin && value < sensor.thresholds.criticalMin) {
        await Alert.create({
          userId: req.user.id,
          type: 'sensor',
          severity: 'critical',
          title: `Critical Low ${sensor.type} Alert`,
          message: `${sensor.name} reading (${value} ${sensorData.unit}) is critically low`,
          source: 'Sensor',
          sourceId: sensor._id,
          data: sensorData
        });
        alertCreated = true;
      } else if (sensor.thresholds.criticalMax && value > sensor.thresholds.criticalMax) {
        await Alert.create({
          userId: req.user.id,
          type: 'sensor',
          severity: 'critical',
          title: `Critical High ${sensor.type} Alert`,
          message: `${sensor.name} reading (${value} ${sensorData.unit}) is critically high`,
          source: 'Sensor',
          sourceId: sensor._id,
          data: sensorData
        });
        alertCreated = true;
      } else if (sensor.thresholds.min && value < sensor.thresholds.min) {
        await Alert.create({
          userId: req.user.id,
          type: 'sensor',
          severity: 'warning',
          title: `Low ${sensor.type} Alert`,
          message: `${sensor.name} reading (${value} ${sensorData.unit}) is below threshold`,
          source: 'Sensor',
          sourceId: sensor._id,
          data: sensorData
        });
        alertCreated = true;
      } else if (sensor.thresholds.max && value > sensor.thresholds.max) {
        await Alert.create({
          userId: req.user.id,
          type: 'sensor',
          severity: 'warning',
          title: `High ${sensor.type} Alert`,
          message: `${sensor.name} reading (${value} ${sensorData.unit}) is above threshold`,
          source: 'Sensor',
          sourceId: sensor._id,
          data: sensorData
        });
        alertCreated = true;
      }

      // Emit socket event if alert was created
      if (alertCreated) {
        const io = req.app.get('io');
        io.to(req.user.id.toString()).emit('new-alert', {
          type: 'sensor',
          sensorId: sensor._id
        });
      }
    }

    // Emit real-time data update
    const io = req.app.get('io');
    io.to(req.user.id.toString()).emit('sensor-data', {
      sensorId: sensor._id,
      data: sensorData
    });

    res.status(201).json({
      success: true,
      data: sensorData
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get sensor data
// @route   GET /api/sensors/:id/data
// @access  Private
exports.getSensorData = async (req, res) => {
  try {
    const sensor = await Sensor.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!sensor) {
      return res.status(404).json({
        success: false,
        message: 'Sensor not found'
      });
    }

    const { startDate, endDate, limit = 100 } = req.query;

    const query = { sensorId: sensor._id };

    if (startDate || endDate) {
      query.timestamp = {};
      if (startDate) query.timestamp.$gte = new Date(startDate);
      if (endDate) query.timestamp.$lte = new Date(endDate);
    }

    const data = await SensorData.find(query)
      .sort('-timestamp')
      .limit(parseInt(limit));

    res.json({
      success: true,
      count: data.length,
      data
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get latest sensor reading
// @route   GET /api/sensors/:id/latest
// @access  Private
exports.getLatestReading = async (req, res) => {
  try {
    const sensor = await Sensor.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!sensor) {
      return res.status(404).json({
        success: false,
        message: 'Sensor not found'
      });
    }

    const latestData = await SensorData.findOne({ sensorId: sensor._id })
      .sort('-timestamp');

    res.json({
      success: true,
      data: latestData
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};
