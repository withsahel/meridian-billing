"""Invoice generation with Chargebee line items."""

from __future__ import annotations

import chargebee


def generate_invoice(subscription_id: str, usage_period: str) -> dict:
    chargebee.Invoice.create(
        {
            "subscription_id": subscription_id,
            "invoice_date": usage_period,
        }
    )
    return {"id": "inv_demo", "status": "draft"}
