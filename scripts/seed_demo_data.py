#!/usr/bin/env python3
"""Placeholder seed script for local demos — inserts no production data."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    out = root / "scripts" / ".seed_output.json"
    payload = {"status": "ok", "message": "No database configured; demo is static.", "root": str(root)}
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
