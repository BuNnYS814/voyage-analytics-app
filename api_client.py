import os
from typing import Any, Dict

import requests


# Live Render backend URL
# You can override this in prod with the VOYAGE_API_URL env var if needed.
BASE_URL = os.getenv("VOYAGE_API_URL", "https://voyage-analytics-api-c1av.onrender.com")


def _url(path: str) -> str:
    """Build full URL for an endpoint."""
    return f"{BASE_URL.rstrip('/')}{path}"


def predict_price(data: Dict[str, Any]) -> Dict[str, Any]:
    """Call the FastAPI /predict endpoint."""
    try:
        resp = requests.post(_url("/predict"), json=data, timeout=15)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as e:
        return {"error": str(e)}


def get_metrics() -> Dict[str, Any]:
    """Call the FastAPI /metrics endpoint."""
    try:
        resp = requests.get(_url("/metrics"), timeout=10)
        resp.raise_for_status()
        return resp.json()
    except requests.RequestException as e:
        return {"error": str(e)}

