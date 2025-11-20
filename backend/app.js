const express = require('express');
const mongoose = require('mongoose');
const dotenv = require('dotenv');
const cors = require('cors');

dotenv.config();

const app = express();
app.use(express.json());
app.use(cors());

// ROUTES
app.use('/api/auth', require('./routes/auth'));
app.use('/api/worker', require('./routes/worker'));
app.use('/api/public', require('./routes/public'));
app.use('/api/report', require('./routes/report'));
app.use('/api/tips', require('./routes/tips'));

// MongoDB Connect
mongoose.connect(process.env.MONGODB_URI, { useNewUrlParser: true, useUnifiedTopology: true })
.then(()=>app.listen(process.env.PORT, ()=>console.log(`Server running on ${process.env.PORT}`)))
.catch((err)=>console.log(err));