'use strict';

require('dotenv').config();
const express = require('express');

const app = express();
app.use(express.json());

app.get('/health', (_req, res) => {
  res.json({ status: 'ok', service: 'notifications' });
});

const port = process.env.PORT || 3002;
app.listen(port, () => {
  console.log(`notifications listening on ${port}`);
});
