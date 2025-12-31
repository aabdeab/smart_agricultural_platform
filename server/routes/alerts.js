const express = require('express');
const router = express.Router();
const alertController = require('../controllers/alertController');
const { protect } = require('../middleware/auth');

router.use(protect);

router.get('/', alertController.getAlerts);
router.get('/unread', alertController.getUnreadAlerts);
router.put('/:id/read', alertController.markAsRead);
router.put('/:id/resolve', alertController.resolveAlert);
router.delete('/:id', alertController.deleteAlert);

module.exports = router;
