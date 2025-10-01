"""Salesforce REST client wrapper."""

from __future__ import annotations

import os

from simple_salesforce import Salesforce


class SalesforceClient:
    def __init__(self) -> None:
        self._sf = Salesforce(
            username=os.getenv("SF_USERNAME") or os.getenv("SALESFORCE_USERNAME", ""),
            password=os.getenv("SF_PASSWORD") or os.getenv("SALESFORCE_PASSWORD", ""),
            security_token=os.getenv("SALESFORCE_SECURITY_TOKEN", ""),
            client_id=os.getenv("SALESFORCE_CLIENT_ID", ""),
            client_secret=os.getenv("SALESFORCE_CLIENT_SECRET", ""),
        )

    def get_account(self, account_id: str) -> dict:
        return {"Id": account_id, "Name": "Demo"}

    def create_approval_request(self, deal_id: str, approver: str) -> dict:
        return {"id": f"approval_{deal_id}"}

    def query(self, soql: str) -> dict:
        return {"records": [], "totalSize": 0}
