"""Pure validation and estimation rules for the bus tracking project."""
from math import isfinite


def validate_gps(latitude, longitude):
    """Return (is_valid, reason) for geographic coordinates."""
    try:
        lat, lon = float(latitude), float(longitude)
    except (TypeError, ValueError):
        return False, "not_numeric"
    if not isfinite(lat) or not isfinite(lon):
        return False, "not_finite"
    if not -90 <= lat <= 90:
        return False, "latitude_out_of_range"
    if not -180 <= lon <= 180:
        return False, "longitude_out_of_range"
    return True, "ok"


def estimate_eta(distance_km, speed_kmh):
    """Return ETA in minutes, or None when the estimate cannot be computed."""
    try:
        distance, speed = float(distance_km), float(speed_kmh)
    except (TypeError, ValueError):
        return None
    if not isfinite(distance) or not isfinite(speed) or distance < 0 or speed <= 0:
        return None
    return round(distance / speed * 60, 1)


def crowd_level(passengers, capacity):
    """Classify occupancy; preserve over-capacity information."""
    try:
        count, limit = int(passengers), int(capacity)
    except (TypeError, ValueError):
        return "unknown"
    if count < 0 or limit <= 0:
        return "unknown"
    if count > limit:
        return "over_capacity"
    ratio = count / limit
    if ratio < 0.5:
        return "low"
    if ratio < 0.85:
        return "moderate"
    return "high"
