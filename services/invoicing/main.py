"""Invoicing, dunning, NetSuite revrec."""

from __future__ import annotations

import os
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_ROOT / "shared"))

import chargebee  # noqa: E402
import stripe  # noqa: E402
from dotenv import load_dotenv  # noqa: E402
from fastapi import FastAPI  # noqa: E402

load_dotenv(_ROOT / ".env")

stripe.api_key = os.getenv("STRIPE_SECRET_KEY", "")
chargebee.configure(os.getenv("CHARGEBEE_API_KEY", ""), os.getenv("CHARGEBEE_SITE", "meridian"))

app = FastAPI(title="Meridian Invoicing", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "invoicing"}


@app.post("/invoices/{invoice_id}/revrec")
def manual_revrec(invoice_id: str) -> dict:
    """BUG 5 counterpart: revrec only triggered manually, not from Stripe webhook."""
    from services.revrec import post_revenue_recognition

    return post_revenue_recognition(invoice_id, "cust_demo", 10000, "2026-04-01T00:00:00Z")
