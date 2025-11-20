const express = require('express');
const router = express.Router();
const Tip = require('../models/Tip');

// Create a new tip (user or admin)
router.post('/create', async (req, res) => {
  const { title, description, category, userId, photoUrl } = req.body;
  try {
    const tip = new Tip({ title, description, category, userId, photoUrl, approved: false });
    await tip.save();
    res.json(tip);
  } catch (error) {
    res.status(400).json({ error: error.message });
  }
});

// Approve a tip (admin only)
router.patch('/approve/:id', async (req, res) => {
  try {
    const tip = await Tip.findByIdAndUpdate(req.params.id, { approved: true }, { new: true });
    res.json(tip);
  } catch (error) {
    res.status(400).json({ error: error.message });
  }
});

// Get approved tips
router.get('/all', async (req, res) => {
  try {
    const tips = await Tip.find({ approved: true });
    res.json(tips);
  } catch (error) {
    res.status(400).json({ error: error.message });
  }
});

module.exports = router;