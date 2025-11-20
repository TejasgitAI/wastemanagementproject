const mongoose = require('mongoose');

const userSchema = new mongoose.Schema({
  name: String,
  email: String,
  password: String,
  role: { type: String, enum: ['citizen', 'worker', 'admin'], default: 'citizen' },
  perks: { type: Number, default: 0 },
  location: {
    type: { type: String, enum: ['Point'], default: 'Point'},
    coordinates: [Number]
  }
}, { timestamps: true });

userSchema.index({ location: "2dsphere" });
module.exports = mongoose.model('User', userSchema);