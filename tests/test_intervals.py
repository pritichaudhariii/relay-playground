import pytest

from shiftplan import Interval, merge, subtract, total_minutes


def test_interval_must_have_positive_length():
    with pytest.raises(ValueError):
        Interval(60, 60)
    assert Interval(60, 90).minutes == 30


def test_merge_combines_overlapping_intervals():
    shifts = [Interval(600, 720), Interval(540, 630), Interval(900, 960)]
    assert merge(shifts) == [Interval(540, 720), Interval(900, 960)]
    assert merge([]) == []
    assert merge([Interval(540, 600), Interval(600, 660)]) == [Interval(540, 660)]


def test_subtract_returns_the_free_time():
    day = Interval(540, 1020)
    busy = [Interval(600, 660), Interval(630, 700), Interval(1000, 1100)]
    assert subtract(day, busy) == [Interval(540, 600), Interval(700, 1000)]
    assert subtract(day, []) == [day]


def test_total_counts_overlap_once():
    assert total_minutes([Interval(0, 60), Interval(30, 90)]) == 90
