"""Subscription create / upgrade / cancel."""

from __future__ import annotations

import os

import chargebee
from clients.hubspot_client import HubSpotClient


def create_subscription(customer: str, tier: str, billing_period: str) -> dict:
    chargebee.Subscription.create(
        {
            "customer_id": customer,
            "plan_id": f"{tier}_{billing_period}",
        }
    )
    return {"id": "sub_demo", "status": "active"}


def upgrade_subscription(sub_id: str, new_tier: str) -> dict:
    chargebee.Subscription.update(sub_id, {"plan_id": new_tier})
    HubSpotClient().create_deal({"dealname": f"Upgrade {sub_id}", "pipeline": "default"})
    return {"id": sub_id, "tier": new_tier}


def cancel_subscription(sub_id: str, reason: str) -> dict:
    chargebee.Subscription.cancel(sub_id, {"end_of_term": True})
    return {"id": sub_id, "status": "cancelled", "reason": reason}
