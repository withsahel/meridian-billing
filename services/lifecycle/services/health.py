"""Payment distress and provisioning pause."""

from __future__ import annotations


def detect_payment_distress(customer_id: str) -> int:
    return 0


def pause_provisioning(customer_id: str) -> None:
    return None


def resume_on_payment(customer_id: str) -> None:
    return None
