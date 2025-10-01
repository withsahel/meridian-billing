"""Product catalog and tier feature flags.

Products do not carry pricing. Pricing lives in:
  - PRICEBOOK_ENTRIES (pricing.py)  — MSRP / base unit price per currency
  - RATE_PLANS (pricing.py)         — charge structure (fees, allowances, overages)

PLAN_TIERS declares what each tier *is* (features and entitlements), not what it costs.
"""

from __future__ import annotations

from .features import FEATURE_CATALOG, PLAN_FEATURES

PLAN_TIERS: dict[str, dict] = {
    "starter": {
        "name": "Starter",
        "base_seats": 5,
        "features": {
            "sso": False,
            "scim": False,
            "api_access": True,
            "api_rate_limit_rpm": 60,
            "seats": 5,
            "active_projects": 3,
            "child_jobs": False,
            "advanced_reporting": False,
            "multi_entity_rollups": False,
            "salesforce_cpq": False,
            "netsuite_erp": False,
            "docusign_sync": False,
            "audit_log_retention_days": 90,
        },
    },
    "professional": {
        "name": "Professional",
        "base_seats": 25,
        "features": {
            "sso": True,
            "scim": False,
            "api_access": True,
            "api_rate_limit_rpm": 300,
            "seats": 25,
            "active_projects": 15,
            "child_jobs": True,
            "advanced_reporting": True,
            "multi_entity_rollups": False,
            "salesforce_cpq": False,  # add-on
            "netsuite_erp": False,
            "docusign_sync": True,
            "audit_log_retention_days": 365,
        },
    },
    "business": {
        "name": "Business",
        "base_seats": 100,
        "features": {
            "sso": True,
            "scim": False,  # add-on
            "api_access": True,
            "api_rate_limit_rpm": 3000,
            "seats": 100,
            "active_projects": None,  # unlimited
            "child_jobs": True,
            "advanced_reporting": True,
            "multi_entity_rollups": True,
            "salesforce_cpq": True,
            "netsuite_erp": True,
            "docusign_sync": True,
            "audit_log_retention_days": 1095,  # 3 years
        },
    },
    "enterprise": {
        "name": "Enterprise",
        "base_seats": 500,              # 500+, negotiated per contract
        "features": {
            "sso": True,
            "scim": True,
            "api_access": True,
            "api_rate_limit_rpm": None,  # custom per contract
            "seats": None,               # negotiated
            "active_projects": None,
            "child_jobs": True,
            "advanced_reporting": True,
            "multi_entity_rollups": True,
            "salesforce_cpq": True,
            "netsuite_erp": True,
            "docusign_sync": True,
            "audit_log_retention_days": None,  # custom per contract
        },
    },
}


def get_product_catalog() -> dict[str, dict]:
    return PLAN_TIERS


def get_tier_features(tier: str) -> dict:
    return PLAN_TIERS.get(tier, {}).get("features", {})


def get_tier_feature_definitions(tier: str) -> list[dict]:
    """Return full feature definitions (kind, unit, entitlement) for every feature on a plan."""
    return [
        {"name": name, **FEATURE_CATALOG[name]}
        for name in PLAN_FEATURES.get(tier, [])
        if name in FEATURE_CATALOG
    ]
