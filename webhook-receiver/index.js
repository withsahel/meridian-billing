'use strict';

require('dotenv').config();
const express = require('express');
const Stripe = require('stripe');
const handlers = require('./handlers/stripe-events');
const chargebeeHandlers = require('./handlers/chargebee-events');

const app = express();
const stripe = new Stripe(process.env.STRIPE_SECRET_KEY || 'sk_test_placeholder');

app.post(
  '/webhook/stripe',
  express.raw({ type: 'application/json' }),
  (req, res, next) => handlers.stripeEvents(stripe, req, res, next)
);

app.post('/webhook/chargebee', express.json(), chargebeeHandlers.chargebeeEvents);

app.get('/health', (_req, res) => {
  res.json({ status: 'ok', service: 'webhook-receiver' });
});

const port = process.env.PORT || 3001;
app.listen(port, () => {
  console.log(`webhook-receiver listening on ${port}`);
});
