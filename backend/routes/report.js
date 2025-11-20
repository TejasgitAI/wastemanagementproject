const express = require('express');
const router = express.Router();
const Report = require('../models/Report');
// You should add authentication and file upload middleware

// Submit a new waste heap report
router.post('/create', async (req, res) => {
  const { citizenId, description, photoUrl, latitude, longitude } = req.body;
  try {
    const report = new Report({
      citizenId, description, photoUrl,
      location: { type: 'Point', coordinates: [longitude, latitude] }
    });
    await report.save();
    res.json(report);
  } catch (error) {
    res.status(400).json({ error: error.message });
  }
});

// Get nearby unclaimed reports
router.get('/nearby', async (req, res) => {
  const { longitude, latitude, maxDist=3000 } = req.query;
  try {
    const reports = await Report.find({
      status: "new",
      location: {
        $near: {
          $geometry: { type: 'Point', coordinates: [parseFloat(longitude), parseFloat(latitude)] },
          $maxDistance: parseInt(maxDist)
        }
      }
    });
    res.json(reports);
  } catch (error) {
    res.status(400).json({ error: error.message });
  }
});

// Claim and mark as cleaned
router.patch('/claim', async (req, res) => {
  const { workerId, reportId } = req.body;
  try {
    // Assign this to worker, set status to claimed
    const report = await Report.findByIdAndUpdate(
      reportId,
      { claimedBy: workerId, status: 'claimed' },
      { new: true }
    );
    res.json(report);
  } catch (error) {
    res.status(400).json({ error: error.message });
  }
});
module.exports = router;