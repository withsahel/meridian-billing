"""Abstract tax adapter."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class TaxAdapter(ABC):
    @abstractmethod
    def calculate_tax(self, transaction: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError

    def commit_transaction(self, tx_id: str) -> dict:
        return {"id": tx_id, "committed": True}

    def void_transaction(self, tx_id: str) -> dict:
        return {"id": tx_id, "voided": True}

    def get_nexus_registrations(self) -> list[str]:
        return []

    def health_check(self) -> bool:
        return True
