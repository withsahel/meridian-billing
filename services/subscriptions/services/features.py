"""Feature catalog — maps every entitlement to its kind and plan availability.

The FEATURE_CATALOG drives entitlement checks at runtime. PLAN_FEATURES declares
which features each rate plan includes, matching the pricing page tier matrix.
"""

from __future__ import annotations

# Feature definitions keyed by feature name.
# kind mirrors the DSL: boolean, licensed_quantity, consumable, enum, configuration.
FEATURE_CATALOG: dict[str, dict] = {
    # ── Seat & capacity ─────────────────────────────────────────────────────
    "user_seats": {
        "kind": "licensed_quantity",
        "unit": "seat",
        "description": "Number of named user seats included in the plan.",
    },
    "active_projects": {
        "kind": "licensed_quantity",
        "unit": "project",
        "description": "Maximum concurrent active projects.",
    },
    "child_jobs": {
        "kind": "boolean",
        "entitlement": "child_jobs",
        "description": "Create sub-phases and child jobs under a parent project.",
    },
    # ── Platform ─────────────────────────────────────────────────────────────
    "advanced_reporting": {
        "kind": "boolean",
        "entitlement": "advanced_reporting",
        "description": "Advanced reporting dashboards and BI export.",
    },
    "multi_entity_rollups": {
        "kind": "boolean",
        "entitlement": "multi_entity_rollups",
        "description": "Consolidated financial views across multiple entities.",
    },
    "custom_objects": {
        "kind": "boolean",
        "entitlement": "custom_objects",
        "description": "Custom data objects and workflow builders.",
    },
    # ── Identity & security ──────────────────────────────────────────────────
    "sso_access": {
        "kind": "boolean",
        "entitlement": "sso_access",
        "description": "SAML 2.0 single sign-on.",
    },
    "scim_provisioning": {
        "kind": "boolean",
        "entitlement": "scim_provisioning",
        "description": "SCIM-based user provisioning and deprovisioning.",
    },
    "audit_log_retention": {
        "kind": "configuration",
        "value_type": "duration",
        "description": "How long audit log events are retained.",
    },
    "data_region": {
        "kind": "enum",
        "values": ["us", "eu", "dedicated"],
        "description": "Allowed data residency regions.",
    },
    # ── API usage ────────────────────────────────────────────────────────────
    "api_calls": {
        "kind": "consumable",
        "unit": "request",
        "description": "REST API requests counted against the monthly rate limit.",
    },
    "api_rate_limit": {
        "kind": "configuration",
        "value_type": "integer",
        "description": "Per-minute REST API rate limit (req/min).",
    },
    # ── Integrations ─────────────────────────────────────────────────────────
    "salesforce_cpq": {
        "kind": "boolean",
        "entitlement": "salesforce_cpq",
        "description": "Salesforce CPQ / CRM bi-directional sync.",
    },
    "netsuite_erp": {
        "kind": "boolean",
        "entitlement": "netsuite_erp",
        "description": "NetSuite ERP journal entry and revenue schedule handoff.",
    },
    "docusign_sync": {
        "kind": "boolean",
        "entitlement": "docusign_sync",
        "description": "DocuSign contract envelope sync.",
    },
    # ── Support & success ────────────────────────────────────────────────────
    "support_tier": {
        "kind": "enum",
        "values": ["email", "email_chat", "priority_phone", "named_team"],
        "description": "Support channel and response commitment.",
    },
    "uptime_sla": {
        "kind": "configuration",
        "value_type": "decimal",
        "description": "Contractual uptime SLA percentage (e.g. 99.9).",
    },
    "onboarding": {
        "kind": "enum",
        "values": ["self_serve", "guided_setup", "quarterly_business_reviews", "dedicated_solutions_engineer"],
        "description": "Onboarding experience provided at plan activation.",
    },
}

# Per-plan feature inclusions. Order matches the pricing matrix top-to-bottom.
PLAN_FEATURES: dict[str, list[str]] = {
    "starter": [
        "user_seats",
        "active_projects",
        "api_calls",
        "api_rate_limit",
        "support_tier",
        "onboarding",
        "audit_log_retention",
        "data_region",
    ],
    "professional": [
        "user_seats",
        "active_projects",
        "child_jobs",
        "api_calls",
        "api_rate_limit",
        "advanced_reporting",
        "sso_access",
        "docusign_sync",
        "support_tier",
        "onboarding",
        "audit_log_retention",
        "data_region",
        "uptime_sla",
    ],
    "business": [
        "user_seats",
        "active_projects",
        "child_jobs",
        "api_calls",
        "api_rate_limit",
        "advanced_reporting",
        "multi_entity_rollups",
        "custom_objects",
        "sso_access",
        "scim_provisioning",
        "salesforce_cpq",
        "netsuite_erp",
        "docusign_sync",
        "support_tier",
        "onboarding",
        "audit_log_retention",
        "data_region",
        "uptime_sla",
    ],
    "enterprise": [
        "user_seats",
        "active_projects",
        "child_jobs",
        "api_calls",
        "api_rate_limit",
        "advanced_reporting",
        "multi_entity_rollups",
        "custom_objects",
        "sso_access",
        "scim_provisioning",
        "salesforce_cpq",
        "netsuite_erp",
        "docusign_sync",
        "support_tier",
        "onboarding",
        "audit_log_retention",
        "data_region",
        "uptime_sla",
    ],
}


def get_plan_features(plan: str) -> list[str]:
    return PLAN_FEATURES.get(plan, [])


def check_entitlement(plan: str, feature: str) -> bool:
    """Return True if the given plan includes the feature."""
    features = PLAN_FEATURES.get(plan, [])
    return feature in features
