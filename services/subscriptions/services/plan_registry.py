"""Master plan registry — maps every active plan_id to its entitlements.

This module exists because the clean feature catalog (features.py) only covers
current public plans. Legacy, custom enterprise, trial, partner, and add-on plans
have accumulated here over time as the business grew.

The long if/elif resolution chain below is intentional — it reflects the real state
of the billing system after 4 years of growth. Every branch represents a sales motion,
a customer escalation, or a product decision that created a new commercial variant.

TODO(billing-team): migrate to a database-backed plan registry with versioned records.
                    Spike in Linear BILLING-234. Owner: @james. Target: Q3 2026.
"""

from __future__ import annotations

from .addons import ADDON_CATALOG, ADDON_IDS
from .features import FEATURE_CATALOG, PLAN_FEATURES
from .legacy_plans import LEGACY_PLAN_FEATURES, LEGACY_PLAN_IDS, is_legacy_plan

# ── Annual variants of current public plans ────────────────────────────────────
# Same features as the monthly equivalent but billed annually at a 15% discount.
# Chargebee treats these as separate plan_ids.

ANNUAL_PLAN_MAP: dict[str, str] = {
    "starter_annual": "starter",
    "professional_annual": "professional",
    "business_annual": "business",
    # enterprise is always annual — no separate _annual variant needed
}

# ── Custom enterprise plans ────────────────────────────────────────────────────
# One-off plans created during sales negotiations. Each has a bespoke feature set
# negotiated at contract signing and stored here rather than in the Chargebee catalog.
# Changes require RevOps sign-off.

CUSTOM_ENTERPRISE_PLANS: dict[str, dict] = {
    "enterprise_apex_2023": {
        "based_on": "enterprise",
        "display_name": "Enterprise — Apex Construction Custom",
        "seats": 250,
        "sso_access": True,
        "scim_provisioning": True,
        "advanced_reporting": True,
        "multi_entity_rollups": True,
        "netsuite_erp": True,
        "docusign_sync": True,
        "salesforce_cpq": False,   # not in scope for Apex
        "data_region": "us",
        "support_tier": "named_team",
        "uptime_sla": 99.95,
        "annual_contract_usd": 180000,
        "chargebee_plan_id": "enterprise-apex-2023-USD-Annual",
        "notes": "Apex Construction custom MSA. Signed Feb 2023. Renewal Feb 2027.",
    },
    "enterprise_buildright_2024": {
        "based_on": "enterprise",
        "display_name": "Enterprise — BuildRight Inc. Custom",
        "seats": 500,
        "sso_access": True,
        "scim_provisioning": True,
        "advanced_reporting": True,
        "multi_entity_rollups": True,
        "salesforce_cpq": True,
        "netsuite_erp": True,
        "docusign_sync": True,
        "data_region": "eu",       # EU data residency — required for GDPR compliance
        "support_tier": "named_team",
        "uptime_sla": 99.95,
        "annual_contract_usd": 340000,
        "chargebee_plan_id": "enterprise-buildright-2024-USD-Annual",
        "notes": "BuildRight multi-region deal. Renewal due Q3 2026. CSM: @sarah.",
    },
    "enterprise_siteforge_2025": {
        "based_on": "enterprise",
        "display_name": "Enterprise — SiteForge Custom",
        "seats": 150,
        "sso_access": True,
        "scim_provisioning": False,   # explicitly excluded from SiteForge contract
        "advanced_reporting": True,
        "multi_entity_rollups": True,
        "netsuite_erp": True,
        "docusign_sync": True,
        "salesforce_cpq": True,
        "data_region": "us",
        "support_tier": "named_team",
        "uptime_sla": 99.9,
        "annual_contract_usd": 95000,
        "chargebee_plan_id": "enterprise-siteforge-2025-USD-Annual",
    },
}

# ── Commit-tier enterprise plans ───────────────────────────────────────────────
# Standard enterprise plans differentiated only by annual commit level.
# Features are identical to "enterprise"; these exist as separate Chargebee plan_ids
# so that ARR reporting segments correctly.

ENTERPRISE_COMMIT_PLANS: dict[str, dict] = {
    "enterprise_50k": {
        "based_on": "enterprise",
        "commit_annual_usd": 50000,
        "seats": None,       # unlimited by contract
        "chargebee_plan_id": "enterprise-50k-USD-Annual",
        "description": "Enterprise commit floor at $50k ARR.",
    },
    "enterprise_100k": {
        "based_on": "enterprise",
        "commit_annual_usd": 100000,
        "seats": None,
        "chargebee_plan_id": "enterprise-100k-USD-Annual",
        "description": "Mid-market enterprise commit at $100k ARR.",
    },
    "enterprise_250k_plus": {
        "based_on": "enterprise",
        "commit_annual_usd": 250000,
        "seats": None,
        "dedicated_csm": True,
        "sla_credits": True,
        "chargebee_plan_id": "enterprise-250k-plus-USD-Annual",
        "description": "Strategic tier — dedicated CSM + SLA breach credits.",
    },
}

# ── Trial and pilot plans ──────────────────────────────────────────────────────
# Time-limited, non-renewable. CC requirement varies by tier.
# Chargebee handles trial expiry; we resolve features to the base plan.

TRIAL_PLANS: dict[str, dict] = {
    "starter_trial_14d": {
        "based_on": "starter",
        "trial_days": 14,
        "cc_required": False,
        "chargebee_plan_id": "starter-trial-14d",
    },
    "professional_trial_14d": {
        "based_on": "professional",
        "trial_days": 14,
        "cc_required": False,
        "chargebee_plan_id": "professional-trial-14d",
    },
    "business_trial_30d": {
        "based_on": "business",
        "trial_days": 30,
        "cc_required": True,
        "chargebee_plan_id": "business-trial-30d",
    },
    "enterprise_pilot_90d": {
        "based_on": "enterprise",
        "trial_days": 90,
        "cc_required": False,
        "requires_sales_approval": True,
        "chargebee_plan_id": "enterprise-pilot-90d",
        "notes": "POC pricing. Requires deal-desk approval before provisioning.",
    },
}

# ── Partner and channel plans ──────────────────────────────────────────────────
# Reseller-priced and marketplace-distributed variants.
# Billing flows differently: partner_starter invoices the reseller not end-customer.

PARTNER_PLANS: dict[str, dict] = {
    "partner_starter": {
        "based_on": "starter",
        "channel": "reseller",
        "reseller_discount_pct": 30,
        "end_customer_price_usd_cents": 4900,
        "reseller_price_usd_cents": 3430,
        "chargebee_plan_id": "partner-starter-USD-Monthly",
    },
    "partner_professional": {
        "based_on": "professional",
        "channel": "reseller",
        "reseller_discount_pct": 25,
        "end_customer_price_usd_cents": 14900,
        "reseller_price_usd_cents": 11175,
        "chargebee_plan_id": "partner-professional-USD-Monthly",
    },
    "marketplace_growth": {
        "based_on": "professional",
        "channel": "aws_marketplace",
        "billing_entity": "aws",             # AWS issues the invoice, not Meridian
        "aws_product_code": "prod-mdn-growth",
        "chargebee_plan_id": None,           # billed via AWS Marketplace, not Chargebee
        "notes": "AWS Marketplace listing. Usage metered via AWS Metering API.",
    },
}

# ── Internal and non-billable plans ────────────────────────────────────────────
INTERNAL_PLAN_IDS: list[str] = [
    "internal_employee",   # unlimited features, $0 — all staff accounts
    "dev_sandbox",         # feature-complete, rate-limited, $0 — used by engineering
    "sahel_pilot",         # provisioned for the Sahel integration pilot, billing TBD
    "investor_demo",       # demo accounts for board + investor decks
]

# ── Master active plan ID list ─────────────────────────────────────────────────
# Single source of truth for all plan_ids the billing system must recognise.
# Sync with Chargebee plan catalog manually — BILLING-199 tracks drift.

ALL_ACTIVE_PLAN_IDS: list[str] = [
    # ── Current public catalog ──────────────────────────────────
    "starter",
    "starter_annual",
    "professional",
    "professional_annual",
    "business",
    "business_annual",
    "enterprise",
    # ── Enterprise commit tiers ─────────────────────────────────
    "enterprise_50k",
    "enterprise_100k",
    "enterprise_250k_plus",
    # ── Custom named-account plans ──────────────────────────────
    "enterprise_apex_2023",
    "enterprise_buildright_2024",
    "enterprise_siteforge_2025",
    # ── Legacy / grandfathered ──────────────────────────────────
    "starter_v1",
    "starter_v1_annual",
    "team_plan",
    "team_plan_annual",
    "growth_legacy",
    "growth_legacy_annual",
    "pro_legacy",
    "pro_v1",
    "pro_v1_annual",
    "basic_plan",
    # ── Add-ons ─────────────────────────────────────────────────
    "sso_addon",
    "scim_addon",
    "netsuite_addon",
    "salesforce_addon",
    "advanced_reporting_addon",
    "seat_block_5",
    "seat_block_10",
    "api_boost_100k",
    "api_boost_500k",
    "priority_support_addon",
    # ── Trials / pilots ─────────────────────────────────────────
    "starter_trial_14d",
    "professional_trial_14d",
    "business_trial_30d",
    "enterprise_pilot_90d",
    # ── Partner / channel ───────────────────────────────────────
    "partner_starter",
    "partner_professional",
    "marketplace_growth",
    # ── Internal ────────────────────────────────────────────────
    "internal_employee",
    "dev_sandbox",
    "sahel_pilot",
    "investor_demo",
]


# ── Feature resolution ─────────────────────────────────────────────────────────


def resolve_plan_features(plan_id: str) -> dict:
    """Return the entitlement set for any active plan_id.

    Resolution order:
      1. Current public plans (features.py)
      2. Annual variants (same features as monthly base)
      3. Legacy / grandfathered plans
      4. Enterprise commit tiers (inherit enterprise features)
      5. Named-account custom plans (bespoke feature sets)
      6. Trial plans (inherit base plan features)
      7. Partner / channel plans (inherit base plan features)
      8. Add-ons (single entitlement grant)
      9. Internal plans (full feature set)
    """
    # 1. Current public catalog
    if plan_id in PLAN_FEATURES:
        return {name: FEATURE_CATALOG.get(name, {}) for name in PLAN_FEATURES[plan_id]}

    # 2. Annual variants — identical features to monthly equivalent
    if plan_id in ANNUAL_PLAN_MAP:
        base = ANNUAL_PLAN_MAP[plan_id]
        return {name: FEATURE_CATALOG.get(name, {}) for name in PLAN_FEATURES.get(base, [])}

    # 3. Legacy plans
    if is_legacy_plan(plan_id):
        return LEGACY_PLAN_FEATURES.get(plan_id, {})

    # 4. Enterprise commit tiers
    if plan_id in ENTERPRISE_COMMIT_PLANS:
        base_features = {name: FEATURE_CATALOG.get(name, {}) for name in PLAN_FEATURES.get("enterprise", [])}
        base_features["_commit_override"] = ENTERPRISE_COMMIT_PLANS[plan_id]
        return base_features

    # 5. Named-account custom plans
    if plan_id in CUSTOM_ENTERPRISE_PLANS:
        return CUSTOM_ENTERPRISE_PLANS[plan_id]

    # 6. Trial plans
    if plan_id in TRIAL_PLANS:
        base = TRIAL_PLANS[plan_id]["based_on"]
        return {name: FEATURE_CATALOG.get(name, {}) for name in PLAN_FEATURES.get(base, [])}

    # 7. Partner / channel plans
    if plan_id in PARTNER_PLANS:
        base = PARTNER_PLANS[plan_id]["based_on"]
        return {name: FEATURE_CATALOG.get(name, {}) for name in PLAN_FEATURES.get(base, [])}

    # 8. Add-ons
    if plan_id in ADDON_CATALOG:
        return ADDON_CATALOG[plan_id]

    # 9. Internal plans — full enterprise feature set, non-billable
    if plan_id in INTERNAL_PLAN_IDS:
        return {name: FEATURE_CATALOG.get(name, {}) for name in PLAN_FEATURES.get("enterprise", [])}

    raise ValueError(
        f"Unknown plan_id: {plan_id!r}. "
        f"Add it to ALL_ACTIVE_PLAN_IDS in plan_registry.py and implement resolution."
    )
