"""Chargebee site client."""

from __future__ import annotations

import os

import chargebee

CHARGEBEE_SITE = os.getenv("CHARGEBEE_SITE", "meridian")


class ChargebeeClient:
    def __init__(self) -> None:
        chargebee.configure(os.getenv("CHARGEBEE_API_KEY", ""), CHARGEBEE_SITE)

    def list_subscriptions(self, customer_id: str) -> list[dict]:
        return []

    def create_invoice(self, subscription_id: str) -> dict:
        return {"id": "cb_inv_demo"}

    def update_subscription(self, subscription_id: str, changes: dict) -> dict:
        return {"id": subscription_id, "status": "active"}
