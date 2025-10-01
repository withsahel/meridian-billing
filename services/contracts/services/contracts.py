"""DocuSign contract generation — BUG 2: escalation not applied on renewal."""

from __future__ import annotations

# TODO: apply price_increase_pct to renewal subscription amount


def generate_contract(customer: str, tier: str, term_months: int, auto_renew: bool = True) -> dict:
    return {
        "envelope_id": "env_demo",
        "customer": customer,
        "tier": tier,
        "auto_renew": auto_renew,
    }


def process_renewal(contract_id: str) -> dict:
    metadata = {"price_increase_pct": 12}
    escalation_pct = metadata.get("price_increase_pct")
    _ = escalation_pct  # BUG: retrieved but never applied to renewal amount
    return {"contract_id": contract_id, "renewed_at": "2026-04-01", "amount": 29900}


def get_contract_status(contract_id: str) -> str:
    return "completed"
