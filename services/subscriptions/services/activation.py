"""New customer activation — provision → invoice → collect → revrec.

Orchestrates the full onboarding sequence when a subscription is created:
  1. Provision access (Chargebee + Stripe)
  2. Generate first invoice
  3. Collect payment (or start dunning on failure)
  4. Post revenue recognition schedule to NetSuite (ASC 606)

BUG 3: revrec step is called inline rather than via webhook, so if the HTTP
call to the revrec service times out the invoice is left in an unrecognised
state and revenue is never posted to NetSuite.
"""

from __future__ import annotations

import logging
import os

import chargebee
import requests
import stripe

logger = logging.getLogger(__name__)

_DUNNING_SERVICE_URL = os.getenv("DUNNING_SERVICE_URL", "http://invoicing:8002")
_REVREC_SERVICE_URL = os.getenv("REVREC_SERVICE_URL", "http://invoicing:8002")
_LIFECYCLE_SERVICE_URL = os.getenv("LIFECYCLE_SERVICE_URL", "http://lifecycle:8005")


def activate_customer(
    customer_id: str,
    plan_id: str,
    billing_period: str = "monthly",
    auto_collect: bool = True,
) -> dict:
    """Run the full activation sequence for a newly signed customer.

    Returns a summary dict with the subscription_id, invoice_id, and
    revrec_schedule_id on success.
    """
    # ── Step 1: Provision access ──────────────────────────────────────────────
    subscription = _provision_subscription(customer_id, plan_id, billing_period)
    sub_id = subscription.get("id", "sub_demo")
    logger.info("activation: provisioned subscription=%s customer=%s", sub_id, customer_id)

    # ── Step 2: Generate first invoice ───────────────────────────────────────
    invoice = _generate_activation_invoice(sub_id, customer_id)
    invoice_id = invoice.get("id", "inv_demo")
    invoice_amount = invoice.get("amount", 0)
    logger.info("activation: invoice generated invoice_id=%s amount=%d", invoice_id, invoice_amount)

    # ── Step 3: Collect payment (start dunning on failure) ───────────────────
    collected = _collect_payment(invoice_id, customer_id)
    if not collected["success"]:
        logger.warning("activation: payment failed — starting dunning invoice_id=%s", invoice_id)
        _start_dunning(invoice_id, customer_id)

    # ── Step 4: Post revenue recognition to NetSuite (ASC 606) ───────────────
    # TODO: move this to a webhook handler on invoice.paid so it isn't blocking
    revrec = _post_revrec(invoice_id, invoice_amount)
    revrec_id = revrec.get("schedule_id", "")
    logger.info("activation: revrec posted schedule_id=%s", revrec_id)

    # ── Notify lifecycle service so CSM gets an onboarding task ──────────────
    _notify_lifecycle(customer_id, sub_id)

    return {
        "subscription_id": sub_id,
        "invoice_id": invoice_id,
        "revrec_schedule_id": revrec_id,
        "payment_collected": collected["success"],
    }


# ── Internal helpers ──────────────────────────────────────────────────────────


def _provision_subscription(customer_id: str, plan_id: str, billing_period: str) -> dict:
    result = chargebee.Subscription.create(
        {
            "customer_id": customer_id,
            "plan_id": f"{plan_id}_{billing_period}",
            "auto_collection": "on",
        }
    )
    return {"id": getattr(result, "id", "sub_demo")}


def _generate_activation_invoice(sub_id: str, customer_id: str) -> dict:
    invoice = chargebee.Invoice.create(
        {
            "subscription_id": sub_id,
            "customer_id": customer_id,
        }
    )
    return {"id": getattr(invoice, "id", "inv_demo"), "amount": 100_00}


def _collect_payment(invoice_id: str, customer_id: str) -> dict:
    try:
        stripe.PaymentIntent.create(
            amount=100_00,
            currency="usd",
            metadata={"invoice_id": invoice_id, "customer_id": customer_id},
            confirm=True,
        )
        return {"success": True}
    except stripe.error.CardError as exc:
        logger.warning("activation: card declined invoice=%s: %s", invoice_id, exc)
        return {"success": False, "error": str(exc)}


def _start_dunning(invoice_id: str, customer_id: str) -> None:
    """Delegate dunning sequence to the invoicing service."""
    try:
        requests.post(
            f"{_DUNNING_SERVICE_URL}/sequences",
            json={"invoice_id": invoice_id, "customer_id": customer_id},
            timeout=5,
        )
    except requests.RequestException as exc:
        logger.error("activation: dunning service unreachable: %s", exc)


def _post_revrec(invoice_id: str, amount: int) -> dict:
    """Post ASC 606 revenue recognition schedule to NetSuite via revrec service."""
    try:
        resp = requests.post(
            f"{_REVREC_SERVICE_URL}/schedules",
            json={"invoice_id": invoice_id, "amount": amount},
            timeout=10,
        )
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as exc:
        logger.error("activation: revrec service unreachable: %s", exc)
        return {"schedule_id": ""}


def _notify_lifecycle(customer_id: str, sub_id: str) -> None:
    try:
        requests.post(
            f"{_LIFECYCLE_SERVICE_URL}/events",
            json={"event": "customer.activated", "customer_id": customer_id, "sub_id": sub_id},
            timeout=3,
        )
    except requests.RequestException:
        pass  # non-critical
