"""Salesforce approval workflows."""

from __future__ import annotations


def submit_for_approval(deal_id: str, approver: str, reason: str) -> dict:
    return {"approval_id": f"appr_{deal_id}", "approver": approver}


def check_approval_status(approval_id: str) -> str:
    return "approved"


def recall_approval(approval_id: str) -> None:
    return None
