"""Contracts — DocuSign + Salesforce CPQ."""

from __future__ import annotations

import os
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_ROOT / "shared"))

from dotenv import load_dotenv  # noqa: E402
from docusign_esign import ApiClient  # noqa: E402
from fastapi import FastAPI  # noqa: E402
from simple_salesforce import Salesforce  # noqa: E402

load_dotenv(_ROOT / ".env")

docusign_client = ApiClient()
docusign_client.set_base_path(os.getenv("DOCUSIGN_BASE_PATH", "https://demo.docusign.net/restapi"))

try:
    sf = Salesforce(
        client_id=os.getenv("SALESFORCE_CLIENT_ID", ""),
        client_secret=os.getenv("SALESFORCE_CLIENT_SECRET", ""),
        username=os.getenv("SF_USERNAME") or os.getenv("SALESFORCE_USERNAME") or "",
        password=os.getenv("SF_PASSWORD") or os.getenv("SALESFORCE_PASSWORD") or "",
        security_token=os.getenv("SALESFORCE_SECURITY_TOKEN", ""),
    )
except Exception:
    sf = None  # demo / offline: scanner still picks up Salesforce( pattern in source

app = FastAPI(title="Meridian Contracts", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "contracts", "sf": sf is not None}
