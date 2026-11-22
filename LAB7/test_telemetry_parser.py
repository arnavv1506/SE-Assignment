from hypothesis import given, strategies as st

from telemetry_parser import normalize_route_id, parse_gps_payload, parse_passenger_count


@given(st.text())
def test_route_id_never_crashes(value):
    result = normalize_route_id(value)
    assert result is None or (result and result == result.upper() and len(result) <= 20)


@given(st.one_of(st.none(), st.booleans(), st.floats(allow_nan=True, allow_infinity=True),
                 st.lists(st.integers()), st.dictionaries(st.text(), st.integers())))
def test_passenger_count_never_crashes(value):
    result = parse_passenger_count(value)
    assert result is None or result >= 0


@given(st.text())
def test_gps_json_text_never_crashes(value):
    result = parse_gps_payload(value)
    assert isinstance(result, dict)
    assert result["ok"] is True or isinstance(result["error"], str)


@given(st.floats(allow_nan=False, allow_infinity=False),
       st.floats(allow_nan=False, allow_infinity=False))
def test_valid_coordinate_result_has_geographic_ranges(lat, lon):
    result = parse_gps_payload({"latitude": lat, "longitude": lon})
    if result["ok"]:
        assert -90 <= result["latitude"] <= 90
        assert -180 <= result["longitude"] <= 180
