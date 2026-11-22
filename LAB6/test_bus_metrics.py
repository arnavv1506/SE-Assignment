import pytest

from bus_metrics import crowd_level, estimate_eta, validate_gps


@pytest.mark.parametrize("lat,lon,expected", [
    (0, 0, (True, "ok")),
    (90, 180, (True, "ok")),
    (91, 0, (False, "latitude_out_of_range")),
    (0, -181, (False, "longitude_out_of_range")),
    ("bad", 0, (False, "not_numeric")),
    (float("nan"), 0, (False, "not_finite")),
])
def test_validate_gps(lat, lon, expected):
    assert validate_gps(lat, lon) == expected


@pytest.mark.parametrize("distance,speed,expected", [
    (10, 30, 20.0),
    (0, 30, 0.0),
    (-1, 30, None),
    (10, 0, None),
    ("bad", 20, None),
    (float("inf"), 20, None),
])
def test_estimate_eta(distance, speed, expected):
    assert estimate_eta(distance, speed) == expected


@pytest.mark.parametrize("passengers,capacity,expected", [
    (0, 40, "low"),
    (20, 40, "moderate"),
    (34, 40, "high"),
    (41, 40, "over_capacity"),
    (-1, 40, "unknown"),
    (10, 0, "unknown"),
    ("?", 40, "unknown"),
])
def test_crowd_level(passengers, capacity, expected):
    assert crowd_level(passengers, capacity) == expected
