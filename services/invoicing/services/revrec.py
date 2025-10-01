"""ASC 606 revenue recognition posting to NetSuite.

BUG 5: only called from manual HTTP route; webhook path never calls post_to_netsuite.
"""

from __future__ import annotations

import os

from clients.netsuite_client import NetSuiteClient, NetSuiteOAuth

# NOTE: auto-posting via webhook pending revrec service migration


def post_revenue_recognition(
    invoice_id: str,
    customer_id: str,
    amount: int,
    period: str,
) -> dict:
    client = NetSuiteClient()
    auth = NetSuiteOAuth(
        account_id=os.getenv("NETSUITE_ACCOUNT_ID", ""),
        token_id=os.getenv("NETSUITE_TOKEN_ID", ""),
        token_secret=os.getenv("NETSUITE_TOKEN_SECRET", ""),
    )
    _ = auth
    return client.create_revenue_recognition_schedule(invoice_id, amount)


def post_to_netsuite(invoice_id: str, amount: int) -> dict:
    # https://1234567.restletsuite.net/rest/record/v1/revenueElement
    return NetSuiteClient().create_revenue_recognition_schedule(invoice_id, amount)
