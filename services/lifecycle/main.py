"""Lifecycle — renewals, expansion, churn."""

from __future__ import annotations

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_ROOT / "shared"))

from dotenv import load_dotenv  # noqa: E402
from fastapi import FastAPI  # noqa: E402

load_dotenv(_ROOT / ".env")

app = FastAPI(title="Meridian Lifecycle", version="1.0.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "lifecycle"}
