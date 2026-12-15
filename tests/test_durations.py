import pytest

from shiftplan import format_duration, parse_duration


def test_parse_single_and_combined_parts():
    assert parse_duration("45m") == 45
    assert parse_duration("8h") == 480
    assert parse_duration("1h30m") == 90
    assert parse_duration(" 2d 4h ") == 2 * 1440 + 240
    assert parse_duration("1W") == 10080


@pytest.mark.parametrize("text", ["", "soon", "10", "h", "5x", "1h and a bit"])
def test_parse_rejects_what_is_not_a_duration(text):
    with pytest.raises(ValueError):
        parse_duration(text)


def test_format_uses_the_largest_units():
    assert format_duration(0) == "0m"
    assert format_duration(90) == "1h30m"
    assert format_duration(1440 + 150) == "1d2h30m"
    with pytest.raises(ValueError):
        format_duration(-1)
