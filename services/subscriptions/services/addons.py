"""Add-on line items — standalone billable features purchased on top of a base plan.

Add-ons exist because:
  1. Features were gated post-launch and existing customers were grandfathered.
  2. Sales sold capabilities piecemeal to close deals before the tier restructure.
  3. Some features are only relevant to a subset of customers and don't belong on
     a core tier (e.g. netsuite_addon sold to Professional customers pre-Business tier).

These are separate Chargebee addons that attach to a subscription.
Entitlements are merged at runtime in resolve_plan_features().

TODO: Evaluate collapsing sso_addon, scim_addon into standard tier gates.
      Tracked in BILLING-301.
"""

from __future__ import annotations

ADDON_CATALOG: dict[str, dict] = {
    # ── Identity add-ons ────────────────────────────────────────────────────
    "sso_addon": {
        "display_name": "SSO (SAML) Add-on",
        "entitlement": "sso_access",
        "kind": "boolean",
        "monthly_price_usd_cents": 4900,
        "eligible_base_plans": ["starter", "starter_annual", "starter_v1", "starter_v1_annual"],
        "chargebee_addon_id": "sso-addon-USD-Monthly",
        "description": "SAML 2.0 SSO for Starter customers. Included in Professional+.",
    },
    "scim_addon": {
        "display_name": "SCIM Provisioning Add-on",
        "entitlement": "scim_provisioning",
        "kind": "boolean",
        "monthly_price_usd_cents": 7900,
        "eligible_base_plans": [
            "professional", "professional_annual",
            "pro_legacy", "growth_legacy", "growth_legacy_annual",
        ],
        "chargebee_addon_id": "scim-addon-USD-Monthly",
        "description": "SCIM user lifecycle management. Included in Business+.",
    },
    # ── Integration add-ons ─────────────────────────────────────────────────
    "netsuite_addon": {
        "display_name": "NetSuite ERP Integration",
        "entitlement": "netsuite_erp",
        "kind": "boolean",
        "monthly_price_usd_cents": 19900,
        "eligible_base_plans": [
            "professional", "professional_annual",
            "pro_legacy", "growth_legacy", "growth_legacy_annual",
        ],
        "chargebee_addon_id": "netsuite-addon-USD-Monthly",
        "description": "NetSuite journal entry + revrec handoff. Now included in Business tier.",
        "deprecation_note": "New sales should use Business tier. Existing addon subscribers grandfathered.",
    },
    "salesforce_addon": {
        "display_name": "Salesforce CPQ / CRM Sync",
        "entitlement": "salesforce_cpq",
        "kind": "boolean",
        "monthly_price_usd_cents": 14900,
        "eligible_base_plans": [
            "professional", "professional_annual",
            "growth_legacy", "growth_legacy_annual",
        ],
        "chargebee_addon_id": "salesforce-addon-USD-Monthly",
        "description": "Bi-directional Salesforce CPQ and CRM sync. Included in Business+.",
    },
    "advanced_reporting_addon": {
        "display_name": "Advanced Reporting & BI Export",
        "entitlement": "advanced_reporting",
        "kind": "boolean",
        "monthly_price_usd_cents": 3900,
        "eligible_base_plans": ["starter", "starter_annual", "starter_v1", "starter_v1_annual"],
        "chargebee_addon_id": "advanced-reporting-addon-USD-Monthly",
        "description": "BI-ready exports and custom dashboards. Included in Professional+.",
    },
    # ── Capacity add-ons ────────────────────────────────────────────────────
    "seat_block_5": {
        "display_name": "5 Additional Seats",
        "entitlement": "user_seats",
        "kind": "licensed_quantity",
        "unit": "seat",
        "quantity_granted": 5,
        "monthly_price_usd_cents": 3500,
        "eligible_base_plans": [
            "starter", "starter_annual", "starter_v1", "starter_v1_annual",
            "professional", "professional_annual", "pro_legacy",
            "team_plan", "team_plan_annual",
        ],
        "chargebee_addon_id": "seat-block-5-USD-Monthly",
        "description": "Additional seat blocks in increments of 5.",
    },
    "seat_block_10": {
        "display_name": "10 Additional Seats",
        "entitlement": "user_seats",
        "kind": "licensed_quantity",
        "unit": "seat",
        "quantity_granted": 10,
        "monthly_price_usd_cents": 6500,
        "eligible_base_plans": [
            "starter", "starter_annual",
            "professional", "professional_annual",
            "business", "business_annual",
        ],
        "chargebee_addon_id": "seat-block-10-USD-Monthly",
        "description": "10-seat block; better rate than two 5-seat blocks.",
    },
    "api_boost_100k": {
        "display_name": "API Boost +100k req/mo",
        "entitlement": "api_calls",
        "kind": "consumable",
        "unit": "request",
        "quantity_granted": 100000,
        "monthly_price_usd_cents": 2900,
        "eligible_base_plans": [
            "starter", "starter_annual", "starter_v1",
            "professional", "professional_annual", "pro_legacy",
        ],
        "chargebee_addon_id": "api-boost-100k-USD-Monthly",
    },
    "api_boost_500k": {
        "display_name": "API Boost +500k req/mo",
        "entitlement": "api_calls",
        "kind": "consumable",
        "unit": "request",
        "quantity_granted": 500000,
        "monthly_price_usd_cents": 9900,
        "eligible_base_plans": [
            "professional", "professional_annual",
            "business", "business_annual",
        ],
        "chargebee_addon_id": "api-boost-500k-USD-Monthly",
    },
    # ── Support add-ons ─────────────────────────────────────────────────────
    "priority_support_addon": {
        "display_name": "Priority Support Upgrade",
        "entitlement": "support_tier",
        "kind": "enum",
        "granted_value": "priority_phone",
        "monthly_price_usd_cents": 9900,
        "eligible_base_plans": ["starter", "starter_annual", "starter_v1"],
        "chargebee_addon_id": "priority-support-addon-USD-Monthly",
        "description": "Upgrades support to Priority + phone. Included in Business+.",
    },
}

ADDON_IDS: list[str] = list(ADDON_CATALOG.keys())


def get_addon(addon_id: str) -> dict:
    return ADDON_CATALOG.get(addon_id, {})


def get_addons_for_plan(base_plan_id: str) -> list[str]:
    """Return addon IDs that can be purchased on top of a given base plan."""
    return [
        addon_id
        for addon_id, cfg in ADDON_CATALOG.items()
        if base_plan_id in cfg.get("eligible_base_plans", [])
    ]
