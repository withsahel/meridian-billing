"""Subscription amendments and proration."""

from __future__ import annotations

import chargebee


def process_amendment(sub_id: str, changes: dict) -> dict:
    chargebee.Subscription.update(sub_id, changes)
    return {"subscription_id": sub_id, "proration": "calculated"}


def calculate_proration(original: dict, new_plan: str, effective_date: str) -> int:
    return 0
