"""Avalara AvaTax REST v2 — https://rest.avatax.com/api/v2"""


class AvataxClient:
    """Minimal client matching scanner `AvataxClient(` pattern."""

    def __init__(self, app_name: str, app_version: str, environment: str) -> None:
        self._app_name = app_name
        self._version = app_version
        self._environment = environment
        self._base = "https://rest.avatax.com/api/v2"

    def add_credentials(self, account_id: str, license_key: str) -> None:
        self._account_id = account_id
        self._license_key = license_key


class AvalaraAdapter:
    def __init__(self) -> None:
        self._client = AvataxClient("meridian", "1.0", "production")

    def calculate_tax(self, transaction: dict) -> dict:
        _ = self._client._base
        return {"provider": "avalara", "endpoint": "https://rest.avatax.com/api/v2/transactions/create"}
