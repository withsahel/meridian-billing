"""Meridian subscriptions service — Stripe, Chargebee, catalog, metering."""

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

app = FastAPI(title="Meridian Subscriptions", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "subscriptions"}


@app.get("/api/v1/catalog")
def catalog() -> dict:
    from services.products import get_product_catalog

    return {"tiers": get_product_catalog()}
