# Meridian Billing Platform (demo)

Meridian is a construction SaaS revenue stack demo used by [Sahel](https://github.com/sahel) to exercise static repo scanning, SAHL generation, and attestation narratives. This tree is intentionally **not** wired to production credentials.

## Architecture

| Service | Port | Stack |
|--------|------|--------|
| subscriptions | 8001 | FastAPI — Stripe, Chargebee, catalog, metering |
| invoicing | 8002 | FastAPI — invoices, dunning, NetSuite revrec |
| contracts | 8003 | FastAPI — DocuSign, Salesforce CPQ |
| tax | 8004 | FastAPI — Anrok, Avalara, ColumnTax adapters |
| lifecycle | 8005 | FastAPI — renewals, expansion, churn |
| webhook-receiver | 3001 | Node — Stripe & Chargebee webhooks |
| notifications | 3002 | Node — Slack alerts |
| web | 3030 | Next.js — marketing pricing page (`/pricing`) |

PostgreSQL and Redis are declared in `docker-compose.yml` for parity with a typical deployment.

### Pricing page (Next.js)

The [`web/`](web/) app is a small [Next.js](https://nextjs.org/) surface inspired by the [Vercel subscription payments starter](https://github.com/vercel/nextjs-subscription-payments) ([live demo](https://subscription-payments.vercel.app/)): monthly/yearly toggle, tier cards, and copy that reflects Meridian’s shift from **PLG self-serve** to **mid-market and enterprise**. Run locally:

```bash
cd web && npm install && npm run dev
```

Then open [http://127.0.0.1:3030/pricing](http://127.0.0.1:3030/pricing).

## Local development

1. Copy `.env.example` to `.env` and fill with test keys (never commit `.env`).
2. Python services: create a virtualenv, then from each `services/<name>/` run `pip install -r requirements.txt` with `PYTHONPATH` including `../../shared`.
3. Node services: `npm install` in `webhook-receiver/`, `notifications/`, and `web/`.
4. Optional: `docker compose up --build` from this directory (requires Docker).

## Synthetic git history

To attach a backdated author timeline when publishing this folder as its **own** repository, copy it to a fresh directory, `git init`, then run `bash scripts/create-git-history.sh`. Do **not** run that script blindly against the Sahel monorepo root.

## License

MIT — see [LICENSE](./LICENSE).
