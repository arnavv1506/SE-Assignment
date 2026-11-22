"""Defensive parsing for externally supplied bus telemetry payloads."""
import json
from math import isfinite


def parse_gps_payload(payload):
    """Parse a JSON object with latitude and longitude; return a stable result."""
    try:
        data = json.loads(payload) if isinstance(payload, (str, bytes, bytearray)) else payload
    except (json.JSONDecodeError, UnicodeDecodeError, TypeError, ValueError):
        return {"ok": False, "error": "invalid_json"}
    if not isinstance(data, dict):
        return {"ok": False, "error": "expected_object"}
    try:
        lat = float(data["latitude"])
        lon = float(data["longitude"])
    except (KeyError, TypeError, ValueError, OverflowError):
        return {"ok": False, "error": "invalid_coordinates"}
    if not isfinite(lat) or not isfinite(lon) or not -90 <= lat <= 90 or not -180 <= lon <= 180:
        return {"ok": False, "error": "coordinates_out_of_range"}
    return {"ok": True, "latitude": lat, "longitude": lon}


def parse_passenger_count(value):
    """Accept a nonnegative integer or a digit-only string."""
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value if value >= 0 else None
    if isinstance(value, str) and value.strip().isdigit():
        return int(value.strip())
    return None


def normalize_route_id(value):
    """Return a normalized route identifier or None for unusable input."""
    if not isinstance(value, (str, int)) or isinstance(value, bool):
        return None
    normalized = str(value).strip().upper()
    if not normalized or len(normalized) > 20 or not normalized.isalnum():
        return None
    return normalized
