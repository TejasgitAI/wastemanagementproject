const mongoose = require('mongoose');
const reportSchema = new mongoose.Schema({
  citizenId: { type: mongoose.Schema.Types.ObjectId, ref: 'User' },
  description: String,
  photoUrl: String,
  location: {
    type: { type: String, enum: ['Point'], default: 'Point' },
    coordinates: [Number]
  },
  status: { type: String, enum: ['new', 'claimed', 'cleaned', 'verified'], default: 'new' },
  claimedBy: { type: mongoose.Schema.Types.ObjectId, ref: 'User' },
  cleanedPhotoUrl: String,
  timestamps: true
});
reportSchema.index({ location: '2dsphere' });
module.exports = mongoose.model('Report', reportSchema);