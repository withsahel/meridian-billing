"""Renewal detection — BUG 6: automation behind disabled env flag."""

from __future__ import annotations

import logging
import os

from clients.hubspot_client import HubSpotClient

logger = logging.getLogger(__name__)

# TODO: enable ENABLE_RENEWAL_AUTOMATION after CSM workflow sign-off


def check_upcoming_renewals(lookahead_days: int = 90) -> list[dict]:
    return [{"contract_id": "c1", "expires_in_days": 45}]


def apply_price_increase(contract: dict, renewal: dict) -> dict:
    if os.getenv("ENABLE_RENEWAL_AUTOMATION", "false").lower() == "true":
        return {"applied": True}
    return {"applied": False}


def maybe_create_renewal_deal(contract_id: str) -> None:
    if os.getenv("ENABLE_RENEWAL_AUTOMATION", "false").lower() == "true":
        HubSpotClient().create_deal({"dealname": f"Renewal {contract_id}", "pipeline": "renewals"})
    else:
        logger.info("Renewal automation disabled — skipping HubSpot deal for %s", contract_id)
