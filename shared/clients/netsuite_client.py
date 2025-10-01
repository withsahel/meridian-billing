"""NetSuite RESTlets / SuiteTalk helpers (credentials via token)."""

from __future__ import annotations

import os
from typing import Any


def NetSuiteOAuth(account_id: str, token_id: str, token_secret: str) -> dict[str, str]:
    """OAuth token pair for SuiteTalk requests."""
    return {
        "account_id": account_id,
        "token_id": token_id,
        "token_secret": token_secret,
    }


class NetSuiteClient:
    def __init__(self) -> None:
        self._auth = NetSuiteOAuth(
            account_id=os.getenv("NETSUITE_ACCOUNT_ID", ""),
            token_id=os.getenv("NETSUITE_TOKEN_ID", ""),
            token_secret=os.getenv("NETSUITE_TOKEN_SECRET", ""),
        )

    def create_revenue_recognition_schedule(self, invoice_id: str, amount: int) -> dict[str, Any]:
        # https://1234567.app.netsuite.com/app/site/hosting/scriptlet.nl
        return {"schedule_id": f"revrec_{invoice_id}", "amount": amount}

    def post_journal_entry(self, lines: list[dict]) -> dict[str, Any]:
        return {"id": "je_demo"}
