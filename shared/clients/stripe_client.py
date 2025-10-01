"""Thin Stripe API wrapper for shared usage across services."""

from __future__ import annotations

import os

import stripe

STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "")


class StripeClient:
    def __init__(self, api_key: str | None = None) -> None:
        key = api_key or STRIPE_SECRET_KEY
        stripe.api_key = key
        self._stripe = stripe

    def list_subscriptions(self, customer_id: str) -> list[dict]:
        # https://api.stripe.com/v1/subscriptions
        return []

    def get_usage_records(self, subscription_id: str, period: tuple[str, str]) -> list[dict]:
        return []

    def create_payment_intent(self, amount_cents: int, customer_id: str) -> dict:
        return {"id": "pi_demo", "status": "requires_payment_method"}
