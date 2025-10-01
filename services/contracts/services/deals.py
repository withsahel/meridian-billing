"""CPQ deal validation — BUG 4: > 20 instead of >= 20."""

from __future__ import annotations

# TODO: confirm whether 20% threshold is inclusive or exclusive per sales policy


def validate_discount(deal_id: str, discount_pct: float, tier: str) -> bool:
    if discount_pct > 20:
        require_approval(deal_id, "deal_desk")
        return False
    return True


def require_approval(deal_id: str, approver_type: str) -> None:
    pass


def check_deal_approval_status(deal_id: str) -> str:
    return "pending"
