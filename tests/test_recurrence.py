from datetime import datetime, time

import pytest

from shiftplan import WeeklyRule, next_occurrence, occurrences

MON_THU_9 = WeeklyRule(frozenset({0, 3}), time(9, 0))


def test_rule_needs_valid_weekdays():
    with pytest.raises(ValueError):
        WeeklyRule(frozenset(), time(9, 0))
    with pytest.raises(ValueError):
        WeeklyRule(frozenset({7}), time(9, 0))


def test_next_occurrence_later_the_same_day_and_on_a_later_day():
    monday_early = datetime(2026, 3, 2, 7, 30)  # a Monday
    assert next_occurrence(MON_THU_9, monday_early) == datetime(2026, 3, 2, 9, 0)
    monday_late = datetime(2026, 3, 2, 12, 0)
    assert next_occurrence(MON_THU_9, monday_late) == datetime(2026, 3, 5, 9, 0)


def test_next_occurrence_wraps_to_the_following_week():
    friday = datetime(2026, 3, 6, 10, 0)
    assert next_occurrence(MON_THU_9, friday) == datetime(2026, 3, 9, 9, 0)


def test_occurrences_returns_the_requested_number():
    start = datetime(2026, 3, 1, 0, 0)  # a Sunday
    assert len(occurrences(MON_THU_9, start, 2)) == 2
