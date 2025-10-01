"""Service configuration."""

import os

SERVICE_PORT = int(os.getenv("SERVICE_PORT", "8001"))
