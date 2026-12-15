import pytest
from shiftplan import parse_duration

def test_parse_decimal_durations():
    assert parse_duration("1.5h") == 90
    assert parse_duration("0.5d") == 720
    assert parse_duration("2.5h") == 150
    assert parse_duration("0.25m") == 0
    assert parse_duration("1.5m") == 2
