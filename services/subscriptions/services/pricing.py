"""Rate plans and pricebook entries.

Model: pricebook_entry holds the MSRP (base unit price per currency).
       rate_plan holds the subscription engine — charge structure that references
       pricebook entries for overage and usage unit prices.

RATE_PLANS covers the current public catalog.
Annual variants, legacy, add-on, and custom plans live in plan_registry.py.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


# ── Pricebook entries (MSRP / base unit price) ─────────────────────────────
# Each entry is the canonical per-unit "sticker price" for a product in a given
# currency. Rate plans reference these entries in their overage and usage charges
# rather than hard-coding amounts. Swapping a price means adding a new effective-
# dated record here; every rate plan that references it picks up the change.

PRICEBOOK_ENTRIES: dict[str, dict] = {
    # Seat unit prices — the MSRP per seat/mo before any discount or commitment
    "starter_seat_unit_price": {
        "pricebook": "standard_saas",
        "product": "meridian_platform",
        "unit_price_usd_cents": 4900,   # $49 / seat / mo
        "per": "seat",
        "effective": "2024-01-01",
    },
    "professional_seat_unit_price": {
        "pricebook": "standard_saas",
        "product": "meridian_platform",
        "unit_price_usd_cents": 14900,  # $149 / seat / mo
        "per": "seat",
        "effective": "2024-01-01",
    },
    "business_seat_unit_price": {
        "pricebook": "standard_saas",
        "product": "meridian_platform",
        "unit_price_usd_cents": 44900,  # $449 / seat / mo
        "per": "seat",
        "effective": "2024-01-01",
    },
    # API overage unit price — referenced by every plan's overage charge
    "api_overage_unit_price": {
        "pricebook": "standard_saas",
        "product": "meridian_platform",
        "unit_price_usd_cents": 1,      # $0.01 / request
        "per": "request",
        "effective": "2024-01-01",
    },
    # Additional seat overage — charged when usage exceeds included seat block
    "seat_overage_unit_price": {
        "pricebook": "standard_saas",
        "product": "meridian_platform",
        "unit_price_usd_cents": 1000,   # $10 / overage seat / mo
        "per": "seat",
        "effective": "2024-01-01",
    },
}


# ── Rate plans (Subscription Engine) ──────────────────────────────────────
# Each rate plan declares the full charge structure for a plan: platform fee,
# included allowances, and overage charges that reference PRICEBOOK_ENTRIES.
# Prices live in PRICEBOOK_ENTRIES; this dict owns "how" the customer is billed.

RATE_PLANS: dict[str, dict] = {
    # ── Current monthly plans ───────────────────────────────────────────────
    "starter": {
        "display_name": "Starter",
        "product": "meridian_platform",
        "commitment": "month_to_month",
        "billing": "monthly arrears",
        "rate_schedule": {
            "platform_fee": {
                "charge": "recurring",
                "billing_period": "monthly",
                "amount_usd_cents": 4900,        # $49/mo flat
                "effective": "2024-01-01",
            },
            "seat_allowance": {
                "allowance": "user_seats",
                "quantity": 5,
                "per": "billing_period",
            },
            "api_allowance": {
                "allowance": "api_calls",
                "quantity": 60_000,              # 60k req/mo included (60 rpm × 1000)
                "per": "billing_period",
            },
            "api_overage": {
                "overage": "api_calls",
                "at_pricebook_entry": "api_overage_unit_price",
            },
        },
        "chargebee_plan_id": "starter-USD-Monthly",
    },
    "professional": {
        "display_name": "Professional",
        "product": "meridian_platform",
        "commitment": "month_to_month",
        "billing": "monthly arrears",
        "rate_schedule": {
            "platform_fee": {
                "charge": "recurring",
                "billing_period": "monthly",
                "amount_usd_cents": 14900,       # $149/mo flat
                "effective": "2024-01-01",
            },
            "seat_allowance": {
                "allowance": "user_seats",
                "quantity": 25,
                "per": "billing_period",
            },
            "api_allowance": {
                "allowance": "api_calls",
                "quantity": 300_000,             # 300 rpm × 1000
                "per": "billing_period",
            },
            "api_overage": {
                "overage": "api_calls",
                "at_pricebook_entry": "api_overage_unit_price",
            },
            "seat_overage": {
                "overage": "user_seats",
                "at_pricebook_entry": "seat_overage_unit_price",
            },
        },
        "chargebee_plan_id": "professional-USD-Monthly",
    },
    "business": {
        "display_name": "Business",
        "product": "meridian_platform",
        "commitment": "month_to_month",
        "billing": "monthly arrears",
        "rate_schedule": {
            "platform_fee": {
                "charge": "recurring",
                "billing_period": "monthly",
                "amount_usd_cents": 44900,       # $449/mo flat
                "effective": "2024-01-01",
            },
            "seat_allowance": {
                "allowance": "user_seats",
                "quantity": 100,
                "per": "billing_period",
            },
            "api_allowance": {
                "allowance": "api_calls",
                "quantity": 3_000_000,           # 3000 rpm × 1000
                "per": "billing_period",
            },
            "api_overage": {
                "overage": "api_calls",
                "at_pricebook_entry": "api_overage_unit_price",
            },
            "seat_overage": {
                "overage": "user_seats",
                "at_pricebook_entry": "seat_overage_unit_price",
            },
        },
        "chargebee_plan_id": "business-USD-Monthly",
    },
    "enterprise": {
        "display_name": "Enterprise",
        "product": "meridian_platform",
        "commitment": "annual",
        "billing": "annual advance",             # invoiced upfront per contract
        "rate_schedule": {
            "platform_fee": {
                "charge": "recurring",
                "billing_period": "annual",
                "amount_usd_cents": None,        # custom — resolved via CPQ
                "effective": "2024-01-01",
            },
            "seat_allowance": {
                "allowance": "user_seats",
                "quantity": None,                # 500+, negotiated per contract
                "per": "billing_period",
            },
            "api_allowance": {
                "allowance": "api_calls",
                "quantity": None,                # custom
                "per": "billing_period",
            },
        },
        "chargebee_plan_id": "enterprise-USD-Annual",
    },
    # ── Annual variants (15% discount baked into platform_fee) ─────────────
    "starter_annual": {
        "display_name": "Starter (Annual)",
        "product": "meridian_platform",
        "commitment": "annual",
        "billing": "annual advance",
        "annual_discount_pct": 15,
        "rate_schedule": {
            "platform_fee": {
                "charge": "recurring",
                "billing_period": "annual",
                "amount_usd_cents": 49980,       # $499.80/yr ($41.65/mo effective)
                "effective": "2024-01-01",
            },
            "seat_allowance": {
                "allowance": "user_seats",
                "quantity": 5,
                "per": "billing_period",
            },
            "api_allowance": {
                "allowance": "api_calls",
                "quantity": 60_000,
                "per": "billing_period",
            },
            "api_overage": {
                "overage": "api_calls",
                "at_pricebook_entry": "api_overage_unit_price",
            },
        },
        "chargebee_plan_id": "starter-USD-Annual",
    },
    "professional_annual": {
        "display_name": "Professional (Annual)",
        "product": "meridian_platform",
        "commitment": "annual",
        "billing": "annual advance",
        "annual_discount_pct": 15,
        "rate_schedule": {
            "platform_fee": {
                "charge": "recurring",
                "billing_period": "annual",
                "amount_usd_cents": 152100,      # $1521/yr ($126.75/mo effective)
                "effective": "2024-01-01",
            },
            "seat_allowance": {
                "allowance": "user_seats",
                "quantity": 25,
                "per": "billing_period",
            },
            "api_allowance": {
                "allowance": "api_calls",
                "quantity": 300_000,
                "per": "billing_period",
            },
            "api_overage": {
                "overage": "api_calls",
                "at_pricebook_entry": "api_overage_unit_price",
            },
            "seat_overage": {
                "overage": "user_seats",
                "at_pricebook_entry": "seat_overage_unit_price",
            },
        },
        "chargebee_plan_id": "professional-USD-Annual",
    },
    "business_annual": {
        "display_name": "Business (Annual)",
        "product": "meridian_platform",
        "commitment": "annual",
        "billing": "annual advance",
        "annual_discount_pct": 15,
        "rate_schedule": {
            "platform_fee": {
                "charge": "recurring",
                "billing_period": "annual",
                "amount_usd_cents": 457980,      # $4579.80/yr ($381.65/mo effective)
                "effective": "2024-01-01",
            },
            "seat_allowance": {
                "allowance": "user_seats",
                "quantity": 100,
                "per": "billing_period",
            },
            "api_allowance": {
                "allowance": "api_calls",
                "quantity": 3_000_000,
                "per": "billing_period",
            },
            "api_overage": {
                "overage": "api_calls",
                "at_pricebook_entry": "api_overage_unit_price",
            },
            "seat_overage": {
                "overage": "user_seats",
                "at_pricebook_entry": "seat_overage_unit_price",
            },
        },
        "chargebee_plan_id": "business-USD-Annual",
    },
}


# Chargebee plan_id → internal plan key.
# Used for webhook event → subscription lookup.
_CHARGEBEE_PLAN_ID_MAP: dict[str, str] = {
    "starter-USD-Monthly": "starter",
    "starter-USD-Annual": "starter_annual",
    "professional-USD-Monthly": "professional",
    "professional-USD-Annual": "professional_annual",
    "business-USD-Monthly": "business",
    "business-USD-Annual": "business_annual",
    "enterprise-USD-Annual": "enterprise",
    # Legacy plan IDs still arriving in webhooks
    "starter-v1-USD-Monthly": "starter_v1",
    "starter-v1-USD-Annual": "starter_v1_annual",
    "team-plan-USD-Monthly": "team_plan",
    "team-plan-USD-Annual": "team_plan_annual",
    "growth-legacy-USD-Monthly": "growth_legacy",
    "growth-legacy-USD-Annual": "growth_legacy_annual",
    "pro-legacy-USD-Monthly": "pro_legacy",
    "pro-v1-USD-Monthly": "pro_v1",
    "pro-v1-USD-Annual": "pro_v1_annual",
    "basic-plan-USD-Monthly": "basic_plan",
    # Enterprise commit tiers
    "enterprise-50k-USD-Annual": "enterprise_50k",
    "enterprise-100k-USD-Annual": "enterprise_100k",
    "enterprise-250k-plus-USD-Annual": "enterprise_250k_plus",
    # Named accounts
    "enterprise-apex-2023-USD-Annual": "enterprise_apex_2023",
    "enterprise-buildright-2024-USD-Annual": "enterprise_buildright_2024",
    "enterprise-siteforge-2025-USD-Annual": "enterprise_siteforge_2025",
    # Partner / channel
    "partner-starter-USD-Monthly": "partner_starter",
    "partner-professional-USD-Monthly": "partner_professional",
}


@dataclass
class UnitPriceEntry:
    """MSRP: the base unit price for a product in a specific currency.

    Referenced by rate_plan rate_schedule entries for overage and usage charges.
    Effective-dated — add a new entry for price changes; do not mutate existing ones.
    """
    pricebook: str
    product: str
    unit_price_usd_cents: int
    per: str            # "seat", "request", "gb", etc.
    effective: str      # ISO date string


def resolve_msrp(entry_key: str) -> UnitPriceEntry | None:
    """Look up a pricebook entry by key and return a typed UnitPriceEntry."""
    raw = PRICEBOOK_ENTRIES.get(entry_key)
    if not raw:
        return None
    return UnitPriceEntry(
        pricebook=raw["pricebook"],
        product=raw["product"],
        unit_price_usd_cents=raw["unit_price_usd_cents"],
        per=raw["per"],
        effective=raw["effective"],
    )


def calculate_invoice_total(subscription: dict[str, Any], usage_records: list[dict]) -> int:
    """Compute the invoice total in USD cents for a billing period.

    Uses the rate_plan rate_schedule to resolve the platform fee, then adds
    overage charges by looking up unit prices from PRICEBOOK_ENTRIES.
    """
    plan_id = subscription.get("plan_id", "")
    plan = RATE_PLANS.get(plan_id, {})
    schedule = plan.get("rate_schedule", {})

    # Platform fee
    platform = schedule.get("platform_fee", {})
    base = int(platform.get("amount_usd_cents") or 0)

    # Usage overage: sum usage records against the unit price from pricebook
    overage_total = 0
    for record in usage_records:
        meter = record.get("metric", "")
        qty = int(record.get("quantity", 0))
        # Find the overage charge for this meter in the rate schedule
        overage_key = next(
            (v.get("at_pricebook_entry") for v in schedule.values()
             if isinstance(v, dict) and v.get("overage") == meter and v.get("at_pricebook_entry")),
            None,
        )
        if overage_key:
            entry = resolve_msrp(overage_key)
            if entry:
                overage_total += qty * entry.unit_price_usd_cents

    return base + overage_total
