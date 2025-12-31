const Sensor = require('../models/Sensor');
const SensorData = require('../models/SensorData');
const Crop = require('../models/Crop');
const Irrigation = require('../models/Irrigation');
const IrrigationLog = require('../models/IrrigationLog');
const Alert = require('../models/Alert');

// @desc    Get dashboard statistics
// @route   GET /api/analytics/dashboard
// @access  Private
exports.getDashboardStats = async (req, res) => {
  try {
    const userId = req.user.id;

    // Get counts
    const [
      sensorsCount,
      activeCropsCount,
      irrigationZonesCount,
      unreadAlertsCount
    ] = await Promise.all([
      Sensor.countDocuments({ userId, status: 'active' }),
      Crop.countDocuments({ userId, status: 'active' }),
      Irrigation.countDocuments({ userId, isActive: true }),
      Alert.countDocuments({ userId, isRead: false })
    ]);

    // Get active irrigation zones
    const activeIrrigation = await Irrigation.find({
      userId,
      'currentStatus.isActive': true
    }).select('zoneName currentStatus');

    // Get recent alerts
    const recentAlerts = await Alert.find({
      userId,
      isResolved: false
    })
      .sort('-createdAt')
      .limit(5);

    // Get water usage this month
    const startOfMonth = new Date();
    startOfMonth.setDate(1);
    startOfMonth.setHours(0, 0, 0, 0);

    const waterUsage = await IrrigationLog.aggregate([
      {
        $match: {
          userId,
          startTime: { $gte: startOfMonth }
        }
      },
      {
        $group: {
          _id: null,
          total: { $sum: '$waterUsed.value' }
        }
      }
    ]);

    res.json({
      success: true,
      data: {
        counts: {
          sensors: sensorsCount,
          activeCrops: activeCropsCount,
          irrigationZones: irrigationZonesCount,
          unreadAlerts: unreadAlertsCount
        },
        activeIrrigation,
        recentAlerts,
        waterUsageThisMonth: waterUsage[0]?.total || 0
      }
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get sensor summary statistics
// @route   GET /api/analytics/sensors/summary
// @access  Private
exports.getSensorSummary = async (req, res) => {
  try {
    const userId = req.user.id;
    const { days = 7 } = req.query;

    const startDate = new Date();
    startDate.setDate(startDate.getDate() - parseInt(days));

    const sensors = await Sensor.find({ userId });

    const summaries = await Promise.all(
      sensors.map(async (sensor) => {
        const data = await SensorData.find({
          sensorId: sensor._id,
          timestamp: { $gte: startDate }
        }).sort('timestamp');

        if (data.length === 0) {
          return {
            sensor: {
              id: sensor._id,
              name: sensor.name,
              type: sensor.type
            },
            stats: null
          };
        }

        const values = data.map(d => d.value);
        const avg = values.reduce((a, b) => a + b, 0) / values.length;
        const min = Math.min(...values);
        const max = Math.max(...values);

        return {
          sensor: {
            id: sensor._id,
            name: sensor.name,
            type: sensor.type
          },
          stats: {
            average: Math.round(avg * 100) / 100,
            minimum: min,
            maximum: max,
            dataPoints: data.length,
            latest: data[data.length - 1]
          }
        };
      })
    );

    res.json({
      success: true,
      data: summaries
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get water usage statistics
// @route   GET /api/analytics/water-usage
// @access  Private
exports.getWaterUsageStats = async (req, res) => {
  try {
    const userId = req.user.id;
    const { days = 30 } = req.query;

    const startDate = new Date();
    startDate.setDate(startDate.getDate() - parseInt(days));

    const usageByDay = await IrrigationLog.aggregate([
      {
        $match: {
          userId,
          startTime: { $gte: startDate }
        }
      },
      {
        $group: {
          _id: {
            $dateToString: { format: '%Y-%m-%d', date: '$startTime' }
          },
          totalWater: { $sum: '$waterUsed.value' },
          count: { $sum: 1 }
        }
      },
      {
        $sort: { _id: 1 }
      }
    ]);

    const usageByZone = await IrrigationLog.aggregate([
      {
        $match: {
          userId,
          startTime: { $gte: startDate }
        }
      },
      {
        $lookup: {
          from: 'irrigations',
          localField: 'irrigationId',
          foreignField: '_id',
          as: 'zone'
        }
      },
      {
        $unwind: '$zone'
      },
      {
        $group: {
          _id: '$zone.zoneName',
          totalWater: { $sum: '$waterUsed.value' },
          count: { $sum: 1 }
        }
      }
    ]);

    res.json({
      success: true,
      data: {
        byDay: usageByDay,
        byZone: usageByZone
      }
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get crop health statistics
// @route   GET /api/analytics/crop-health
// @access  Private
exports.getCropHealthStats = async (req, res) => {
  try {
    const userId = req.user.id;

    const crops = await Crop.find({
      userId,
      status: 'active'
    });

    const healthDistribution = crops.reduce((acc, crop) => {
      const status = crop.health.status;
      acc[status] = (acc[status] || 0) + 1;
      return acc;
    }, {});

    const growthStageDistribution = crops.reduce((acc, crop) => {
      const stage = crop.growthStage;
      acc[stage] = (acc[stage] || 0) + 1;
      return acc;
    }, {});

    const diseaseStats = crops.reduce((acc, crop) => {
      return acc + (crop.health.diseases?.length || 0);
    }, 0);

    const pestStats = crops.reduce((acc, crop) => {
      return acc + (crop.health.pests?.length || 0);
    }, 0);

    res.json({
      success: true,
      data: {
        totalCrops: crops.length,
        healthDistribution,
        growthStageDistribution,
        issues: {
          diseases: diseaseStats,
          pests: pestStats
        }
      }
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};
