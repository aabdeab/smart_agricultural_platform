const express = require('express');
const router = express.Router();
const cropController = require('../controllers/cropController');
const { protect } = require('../middleware/auth');

router.use(protect);

router.route('/')
  .get(cropController.getCrops)
  .post(cropController.createCrop);

router.route('/:id')
  .get(cropController.getCrop)
  .put(cropController.updateCrop)
  .delete(cropController.deleteCrop);

router.put('/:id/growth-stage', cropController.updateGrowthStage);
router.post('/:id/health', cropController.updateHealth);
router.post('/:id/fertilization', cropController.addFertilization);

module.exports = router;
