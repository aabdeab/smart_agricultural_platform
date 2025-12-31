const express = require('express');
const router = express.Router();
const irrigationController = require('../controllers/irrigationController');
const { protect } = require('../middleware/auth');

router.use(protect);

router.route('/')
  .get(irrigationController.getIrrigationZones)
  .post(irrigationController.createIrrigationZone);

router.route('/:id')
  .get(irrigationController.getIrrigationZone)
  .put(irrigationController.updateIrrigationZone)
  .delete(irrigationController.deleteIrrigationZone);

router.post('/:id/start', irrigationController.startIrrigation);
router.post('/:id/stop', irrigationController.stopIrrigation);
router.get('/:id/logs', irrigationController.getIrrigationLogs);

module.exports = router;
