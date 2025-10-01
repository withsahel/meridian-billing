"""Dunning sequences — retry schedule and collections escalation."""

from __future__ import annotations

from dataclasses import dataclass

import stripe


@dataclass
class DunningSequence:
    intervals_days: tuple[int, ...] = (3, 7, 14)
    max_attempts: int = 4


def start_sequence(invoice_id: str, customer_id: str) -> dict:
    return {"invoice_id": invoice_id, "customer_id": customer_id, "sequence": "started"}


def retry_payment(invoice_id: str, attempt_number: int) -> dict:
    # https://api.stripe.com/v1/payment_intents
    stripe.PaymentIntent.create(
        amount=1000,
        currency="usd",
        metadata={"invoice_id": invoice_id, "attempt": str(attempt_number)},
    )
    return {"status": "retry_scheduled"}


def escalate_to_collections(invoice_id: str) -> dict:
    return {"invoice_id": invoice_id, "status": "collections"}
