"""Usage metering — Stripe usage records and aggregation.

BUG 1: period_end uses strict < instead of <=, excluding current-period usage from billing.
"""

from __future__ import annotations

from datetime import datetime

import stripe

# TODO: verify billing period alignment with Stripe's period_end semantics


def emit_usage_event(customer_id: str, metric: str, quantity: int) -> None:
    stripe.UsageRecord.create(
        subscription_item="si_demo",
        quantity=quantity,
        timestamp=int(datetime.now().timestamp()),
        action="increment",
    )


def aggregate_usage(customer_id: str, period_start: datetime, period_end: datetime) -> list[dict]:
    return []


def usage_records_to_invoice(subscription_id: str, period_end: datetime) -> list[dict]:
    """Select usage rows billable through period_end.

    Intentional bug: `period_end < now` should be `<=` so current-period usage is included.
    """
    now = datetime.now()
    records: list[dict] = []
    for r in _mock_usage_rows(subscription_id):
        pe = r.get("period_end")
        if isinstance(pe, datetime) and pe < now:
            records.append(r)
    return records


def _mock_usage_rows(subscription_id: str) -> list[dict]:
    return [
        {
            "subscription_id": subscription_id,
            "quantity": 1000,
            "period_end": datetime.now(),
        }
    ]
