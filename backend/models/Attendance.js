const mongoose = require('mongoose');
const attendanceSchema = new mongoose.Schema({
  workerId: { type: mongoose.Schema.Types.ObjectId, ref: 'User' },
  date: String,
  present: Boolean
});
module.exports = mongoose.model('Attendance', attendanceSchema);