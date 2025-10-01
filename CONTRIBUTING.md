# Contributing to Meridian Billing (demo)

This repository is a **demo** of a multi-service billing stack. Changes should preserve:

1. **Static scan signals** — vendor packages, `.env.example` keys, and integration code paths that Sahel’s scanner recognizes.
2. **Intentional narrative bugs** — subtle issues that map to attestation findings; document new ones in the Sahel repo’s demo fixtures, not only here.
3. **Installability** — `pip install` / `npm install` must succeed for declared dependencies.

## Service map

- `services/subscriptions/` — product catalog, rate plans, usage metering, HubSpot hooks.
- `services/invoicing/` — invoices, dunning, amendments, ASC 606 / NetSuite revrec helpers.
- `services/contracts/` — DocuSign envelopes, Salesforce CPQ, discount policies (`config/policies.yml`).
- `services/tax/` — pluggable tax adapters under `adapters/`.
- `services/lifecycle/` — renewals, expansion, churn, health signals.
- `webhook-receiver/` — Stripe and Chargebee inbound webhooks.
- `notifications/` — Slack / outbound alerts.
- `web/` — Next.js App Router app; public **pricing** page (`/pricing`) aligned with product tiers and GTM narrative.
- `shared/clients/` — thin wrappers shared by Python services (PYTHONPATH).

## Pull requests

Keep commits focused; prefer updating `.env.example` and integration stubs together so scanner tests in Sahel stay green.
