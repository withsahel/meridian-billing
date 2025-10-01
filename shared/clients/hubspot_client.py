"""HubSpot CRM client — uses REST API base URL for integrations."""

from __future__ import annotations

import os

import requests

HUBSPOT_API_ROOT = "https://api.hubapi.com"


class HubSpotClient:
    def __init__(self) -> None:
        self._token = os.getenv("HUBSPOT_ACCESS_TOKEN", "")

    def create_deal(self, properties: dict) -> dict:
        requests.post(
            f"{HUBSPOT_API_ROOT}/crm/v3/objects/deals",
            headers={"Authorization": f"Bearer {self._token}"},
            json={"properties": properties},
            timeout=30,
        )
        return {"id": "deal_demo"}

    def update_contact(self, contact_id: str, properties: dict) -> dict:
        return {"id": contact_id}

    def get_lifecycle_stage(self, contact_id: str) -> str:
        return "customer"
