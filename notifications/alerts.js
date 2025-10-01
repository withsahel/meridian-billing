'use strict';

const { WebClient } = require('@slack/web-api');
const hubspot = require('@hubspot/api-client');

const slack = new WebClient(process.env.SLACK_BOT_TOKEN || 'xoxb-placeholder');
const _crm = new hubspot.Client({ accessToken: process.env.HUBSPOT_ACCESS_TOKEN || 'pat-placeholder' });

async function notifyRenewalApproaching(customerId, daysRemaining) {
  await slack.chat.postMessage({
    channel: process.env.SLACK_CHANNEL_REVOPS || '#revenue-ops-alerts',
    text: `Renewal in ${daysRemaining}d for ${customerId}`,
  });
}

async function notifyChurnRisk(customerId, riskScore) {
  await slack.chat.postMessage({
    channel: process.env.SLACK_CHANNEL_REVOPS || '#revenue-ops-alerts',
    text: `Churn risk ${riskScore} for ${customerId}`,
  });
}

async function notifyExpansionOpportunity(customerId, usageMultiple) {
  await slack.chat.postMessage({
    channel: process.env.SLACK_CHANNEL_REVOPS || '#revenue-ops-alerts',
    text: `Expansion signal ${usageMultiple}x for ${customerId}`,
  });
}

async function notifyPaymentDistress(customerId, failedCount) {
  await slack.chat.postMessage({
    channel: process.env.SLACK_CHANNEL_REVOPS || '#revenue-ops-alerts',
    text: `Payment distress: ${failedCount} failures for ${customerId}`,
  });
}

module.exports = {
  notifyRenewalApproaching,
  notifyChurnRisk,
  notifyExpansionOpportunity,
  notifyPaymentDistress,
};
