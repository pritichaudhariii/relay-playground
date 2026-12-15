from datetime import datetime, time
from shiftplan import WeeklyRule, occurrences

def test_occurrences_issue_reproduction():
    rule = WeeklyRule(frozenset({0, 3}), time(9, 0))   # Mondays and Thursdays at 09:00
    result = occurrences(rule, datetime(2026, 3, 1), 3)
    expected = [
        datetime(2026, 3, 2, 9, 0),
        datetime(2026, 3, 5, 9, 0),
        datetime(2026, 3, 9, 9, 0)
    ]
    assert result == expected
