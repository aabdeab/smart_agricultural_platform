const express = require('express');
const router = express.Router();
const analyticsController = require('../controllers/analyticsController');
const { protect } = require('../middleware/auth');

router.use(protect);

router.get('/dashboard', analyticsController.getDashboardStats);
router.get('/sensors/summary', analyticsController.getSensorSummary);
router.get('/water-usage', analyticsController.getWaterUsageStats);
router.get('/crop-health', analyticsController.getCropHealthStats);

module.exports = router;
