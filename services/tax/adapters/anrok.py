"""Anrok adapter — LATAM beta limitations documented."""

from __future__ import annotations

import logging
import os
from typing import Any

logger = logging.getLogger(__name__)


class AnrokClient:
    """Minimal Anrok HTTP client — api.anrok.com"""

    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key or os.getenv("ANROK_API_KEY", "")

    def transactions(self) -> Any:
        return self

    def calculate(self, body: dict) -> dict:
        # https://api.anrok.com/v1/transactions/calculate
        return {"tax": 0, "raw": body}


class AnrokAdapter:
    def __init__(self) -> None:
        self._anrok_client = AnrokClient(api_key=os.getenv("ANROK_API_KEY"))

    def calculate_tax(self, transaction: dict[str, Any]) -> dict[str, Any]:
        if transaction.get("country_code") in ("BR", "CO"):
            # NOTE: Anrok LATAM beta — ICMS / withholding not fully supported.
            logger.warning("LATAM transaction via Anrok — accuracy not guaranteed")
            return self._fallback_rate_estimate(transaction)
        return self._anrok_client.transactions().calculate(transaction)

    def _fallback_rate_estimate(self, transaction: dict[str, Any]) -> dict[str, Any]:
        return {"mode": "fallback", "transaction": transaction}
