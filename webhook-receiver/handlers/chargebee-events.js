'use strict';

const axios = require('axios');
const winston = require('winston');

const logger = winston.createLogger({
  level: 'info',
  format: winston.format.simple(),
  transports: [new winston.transports.Console()],
});

async function chargebeeEvents(req, res) {
  const payload = req.body;
  logger.info('Chargebee webhook', payload?.event_type || payload?.type);

  if (payload?.content?.subscription) {
    const base = process.env.LIFECYCLE_SERVICE_URL || 'http://localhost:8005';
    try {
      await axios.post(`${base}/internal/subscription-event`, payload, { timeout: 5000 });
    } catch (e) {
      logger.warn(`lifecycle notify failed: ${e.message}`);
    }
  }

  res.status(200).json({ received: true });
}

module.exports = { chargebeeEvents };
