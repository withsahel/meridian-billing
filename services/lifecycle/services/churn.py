"""Churn risk scoring."""

from __future__ import annotations

from clients.hubspot_client import HubSpotClient


def calculate_churn_risk(customer_id: str) -> float:
    return 0.3


def create_save_opportunity(customer_id: str, risk_score: float) -> dict:
    if risk_score >= 0.7:
        HubSpotClient().create_deal({"dealname": f"Save {customer_id}", "amount": "50000"})
    return {"customer_id": customer_id}
