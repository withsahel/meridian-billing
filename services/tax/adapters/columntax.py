"""ColumnTax adapter for LATAM."""

from __future__ import annotations

import os
from typing import Any


class ColumnTaxClient:
    def __init__(self) -> None:
        self._base = os.getenv("COLUMNTAX_BASE_URL", "https://api.columntax.com/v1")
        self._key = os.getenv("COLUMNTAX_API_KEY", "")

    def calculate_tax(self, transaction: dict[str, Any]) -> dict[str, Any]:
        return {"provider": "columntax", "base": self._base, "transaction": transaction}


class ColumnTaxAdapter:
    def __init__(self) -> None:
        self._client = ColumnTaxClient()

    def calculate_tax(self, transaction: dict[str, Any]) -> dict[str, Any]:
        return self._client.calculate_tax(transaction)
