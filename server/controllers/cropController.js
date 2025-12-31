const Crop = require('../models/Crop');

// @desc    Get all crops for user
// @route   GET /api/crops
// @access  Private
exports.getCrops = async (req, res) => {
  try {
    const { status, cropType } = req.query;
    const query = { userId: req.user.id };

    if (status) query.status = status;
    if (cropType) query.cropType = cropType;

    const crops = await Crop.find(query).sort('-plantingDate');

    res.json({
      success: true,
      count: crops.length,
      data: crops
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Get single crop
// @route   GET /api/crops/:id
// @access  Private
exports.getCrop = async (req, res) => {
  try {
    const crop = await Crop.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!crop) {
      return res.status(404).json({
        success: false,
        message: 'Crop not found'
      });
    }

    res.json({
      success: true,
      data: crop
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Create new crop
// @route   POST /api/crops
// @access  Private
exports.createCrop = async (req, res) => {
  try {
    req.body.userId = req.user.id;

    const crop = await Crop.create(req.body);

    res.status(201).json({
      success: true,
      data: crop
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Update crop
// @route   PUT /api/crops/:id
// @access  Private
exports.updateCrop = async (req, res) => {
  try {
    let crop = await Crop.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!crop) {
      return res.status(404).json({
        success: false,
        message: 'Crop not found'
      });
    }

    crop = await Crop.findByIdAndUpdate(req.params.id, req.body, {
      new: true,
      runValidators: true
    });

    res.json({
      success: true,
      data: crop
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Delete crop
// @route   DELETE /api/crops/:id
// @access  Private
exports.deleteCrop = async (req, res) => {
  try {
    const crop = await Crop.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!crop) {
      return res.status(404).json({
        success: false,
        message: 'Crop not found'
      });
    }

    await crop.deleteOne();

    res.json({
      success: true,
      message: 'Crop deleted successfully'
    });
  } catch (error) {
    res.status(500).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Update crop growth stage
// @route   PUT /api/crops/:id/growth-stage
// @access  Private
exports.updateGrowthStage = async (req, res) => {
  try {
    const crop = await Crop.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!crop) {
      return res.status(404).json({
        success: false,
        message: 'Crop not found'
      });
    }

    crop.growthStage = req.body.growthStage;
    await crop.save();

    res.json({
      success: true,
      data: crop
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Update crop health
// @route   POST /api/crops/:id/health
// @access  Private
exports.updateHealth = async (req, res) => {
  try {
    const crop = await Crop.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!crop) {
      return res.status(404).json({
        success: false,
        message: 'Crop not found'
      });
    }

    if (req.body.status) {
      crop.health.status = req.body.status;
    }

    if (req.body.disease) {
      crop.health.diseases.push(req.body.disease);
    }

    if (req.body.pest) {
      crop.health.pests.push(req.body.pest);
    }

    await crop.save();

    res.json({
      success: true,
      data: crop
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      message: error.message
    });
  }
};

// @desc    Add fertilization record
// @route   POST /api/crops/:id/fertilization
// @access  Private
exports.addFertilization = async (req, res) => {
  try {
    const crop = await Crop.findOne({
      _id: req.params.id,
      userId: req.user.id
    });

    if (!crop) {
      return res.status(404).json({
        success: false,
        message: 'Crop not found'
      });
    }

    crop.fertilization.push(req.body);
    await crop.save();

    res.json({
      success: true,
      data: crop
    });
  } catch (error) {
    res.status(400).json({
      success: false,
      message: error.message
    });
  }
};
