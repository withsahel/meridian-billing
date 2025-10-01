"""Tax routing — Anrok, Avalara, ColumnTax."""

from __future__ import annotations

import logging
import os
import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_ROOT / "shared"))

from dotenv import load_dotenv  # noqa: E402
from fastapi import FastAPI  # noqa: E402

from adapters.anrok import AnrokAdapter  # noqa: E402
from adapters.avalara import AvataxClient  # noqa: E402
from adapters.columntax import ColumnTaxAdapter  # noqa: E402

load_dotenv(_ROOT / ".env")
logger = logging.getLogger(__name__)

anrok_client = AnrokAdapter()
avatax_client = AvataxClient("meridian", "1.0", "production")
avatax_client.add_credentials(os.getenv("AVALARA_ACCOUNT_ID", ""), os.getenv("AVALARA_LICENSE_KEY", ""))

app = FastAPI(title="Meridian Tax", version="1.0.0")
_col = ColumnTaxAdapter()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "tax"}


@app.post("/tax/calculate")
def calculate(payload: dict) -> dict:
    return anrok_client.calculate_tax(payload)
