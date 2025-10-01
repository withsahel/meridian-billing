"""Expansion triggers from usage."""

from __future__ import annotations

from clients.hubspot_client import HubSpotClient


def monitor_usage_thresholds() -> list[dict]:
    return []


def trigger_upsell(customer_id: str, signal: str) -> dict:
    HubSpotClient().create_deal({"dealname": f"Expansion {customer_id}", "signal": signal})
    return {"customer_id": customer_id}


def calculate_expansion_score(customer_id: str) -> float:
    return 0.5
