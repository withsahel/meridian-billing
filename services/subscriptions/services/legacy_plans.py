"""Grandfathered and deprecated plan definitions.

These plans are no longer sold but remain active for existing customers.
DO NOT remove entries — the subscription engine still resolves entitlements
against these IDs at runtime.

Migration status tracked in Linear project BILLING-LEGACY.
Last audit: 2025-11 — 312 active subscriptions still on legacy plans.
"""

from __future__ import annotations

# Plans sold before the 2022 tier restructure.
# Attempting to migrate these customers to current plans requires sales + legal sign-off.
LEGACY_PLAN_IDS: list[str] = [
    "starter_v1",        # $39/mo, 5 seats — cohort: pre-2021 signups
    "starter_v1_annual", # $398/yr annual variant of starter_v1
    "team_plan",         # $199/mo, 10 seats flat — discontinued Q3 2022
    "team_plan_annual",  # $1990/yr — sold alongside team_plan
    "growth_legacy",     # $299/mo — sat between pro and business; ended Jan 2023
    "growth_legacy_annual",
    "pro_legacy",        # $99/mo — old professional at original launch pricing, ~80 customers
    "pro_v1",            # $89/mo, 15 seats — very early adopter cohort, ~25 customers
    "pro_v1_annual",     # $890/yr — only sold Q2–Q3 2020
    "basic_plan",        # $19/mo, 2 seats — experimental tier, never publicly launched
]

LEGACY_PLAN_FEATURES: dict[str, dict] = {
    "starter_v1": {
        "seats": 5,
        "active_projects": 3,
        "child_jobs": False,
        "api_rate_limit_rpm": 60,
        "sso": False,
        "scim": False,
        "advanced_reporting": False,
        "docusign_sync": False,
        "netsuite_erp": False,
        "support_tier": "email",
        "audit_log_retention_days": 90,
        "data_region": "us",
        "billing_period": "monthly",
        "base_price_usd_cents": 3900,
        "chargebee_plan_id": "starter-v1-USD-Monthly",
    },
    "starter_v1_annual": {
        "seats": 5,
        "active_projects": 3,
        "child_jobs": False,
        "api_rate_limit_rpm": 60,
        "sso": False,
        "advanced_reporting": False,
        "support_tier": "email",
        "billing_period": "annual",
        "base_price_usd_cents": 39800,  # $398/yr = $33.17/mo effective
        "chargebee_plan_id": "starter-v1-USD-Annual",
    },
    "team_plan": {
        "seats": 10,
        "active_projects": 8,
        "child_jobs": False,
        "api_rate_limit_rpm": 150,
        "sso": False,
        "advanced_reporting": False,
        "netsuite_erp": False,
        "support_tier": "email",
        "audit_log_retention_days": 90,
        "billing_period": "monthly",
        "base_price_usd_cents": 19900,
        "chargebee_plan_id": "team-plan-USD-Monthly",
        "deprecation_note": "Rolled into Professional in 2022 restructure.",
    },
    "team_plan_annual": {
        "seats": 10,
        "api_rate_limit_rpm": 150,
        "billing_period": "annual",
        "base_price_usd_cents": 199000,
        "chargebee_plan_id": "team-plan-USD-Annual",
    },
    "growth_legacy": {
        "seats": 50,
        "active_projects": 30,
        "child_jobs": True,
        "api_rate_limit_rpm": 1000,
        "sso": True,
        "scim": False,
        "advanced_reporting": True,
        "multi_entity_rollups": False,
        "salesforce_cpq": False,  # add-on only at this tier
        "netsuite_erp": False,    # add-on only
        "docusign_sync": True,
        "support_tier": "email_chat",
        "audit_log_retention_days": 365,
        "billing_period": "monthly",
        "base_price_usd_cents": 29900,
        "chargebee_plan_id": "growth-legacy-USD-Monthly",
        "deprecation_note": "Replaced by Business tier Jan 2023.",
    },
    "growth_legacy_annual": {
        "seats": 50,
        "api_rate_limit_rpm": 1000,
        "sso": True,
        "advanced_reporting": True,
        "billing_period": "annual",
        "base_price_usd_cents": 299000,
        "chargebee_plan_id": "growth-legacy-USD-Annual",
    },
    "pro_legacy": {
        "seats": 25,
        "active_projects": 15,
        "child_jobs": True,
        "api_rate_limit_rpm": 300,
        "sso": True,
        "advanced_reporting": True,
        "docusign_sync": True,
        "support_tier": "email_chat",
        "audit_log_retention_days": 365,
        "billing_period": "monthly",
        "base_price_usd_cents": 9900,   # $99 — was discounted at launch, never raised
        "chargebee_plan_id": "pro-legacy-USD-Monthly",
        "deprecation_note": "Grandfathered; migration to Professional requires approval.",
    },
    "pro_v1": {
        "seats": 15,
        "api_rate_limit_rpm": 200,
        "sso": False,
        "advanced_reporting": False,
        "billing_period": "monthly",
        "base_price_usd_cents": 8900,
        "chargebee_plan_id": "pro-v1-USD-Monthly",
    },
    "pro_v1_annual": {
        "seats": 15,
        "api_rate_limit_rpm": 200,
        "billing_period": "annual",
        "base_price_usd_cents": 89000,
        "chargebee_plan_id": "pro-v1-USD-Annual",
    },
    "basic_plan": {
        "seats": 2,
        "active_projects": 1,
        "api_rate_limit_rpm": 30,
        "sso": False,
        "advanced_reporting": False,
        "billing_period": "monthly",
        "base_price_usd_cents": 1900,
        "chargebee_plan_id": "basic-plan-USD-Monthly",
        "deprecation_note": "Never launched publicly. 3 internal test accounts only.",
    },
}


def is_legacy_plan(plan_id: str) -> bool:
    return plan_id in LEGACY_PLAN_IDS


def get_legacy_features(plan_id: str) -> dict:
    return LEGACY_PLAN_FEATURES.get(plan_id, {})
