const mongoose = require('mongoose');
const tipSchema = new mongoose.Schema({
  title: String,
  description: String,
  category: String,
  userId: { type: mongoose.Schema.Types.ObjectId, ref: 'User', required: false },
  photoUrl: String,
  approved: { type: Boolean, default: false },
  likes: { type: [mongoose.Schema.Types.ObjectId], ref: 'User', default: [] }
}, { timestamps: true });
module.exports = mongoose.model('Tip', tipSchema);