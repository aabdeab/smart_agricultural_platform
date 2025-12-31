const express = require('express');
const router = express.Router();
const sensorController = require('../controllers/sensorController');
const { protect } = require('../middleware/auth');

// All routes are protected
router.use(protect);

router.route('/')
  .get(sensorController.getSensors)
  .post(sensorController.createSensor);

router.route('/:id')
  .get(sensorController.getSensor)
  .put(sensorController.updateSensor)
  .delete(sensorController.deleteSensor);

router.post('/:id/data', sensorController.addSensorData);
router.get('/:id/data', sensorController.getSensorData);
router.get('/:id/latest', sensorController.getLatestReading);

module.exports = router;
