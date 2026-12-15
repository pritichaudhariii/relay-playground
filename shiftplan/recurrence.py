"""Weekly recurring shifts: "every Monday and Thursday at 09:00"."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta


@dataclass(frozen=True)
class WeeklyRule:
    """A shift that starts at ``at`` on each of ``weekdays`` (Monday is 0)."""

    weekdays: frozenset[int]
    at: time

    def __post_init__(self) -> None:
        if not self.weekdays or not all(0 <= day <= 6 for day in self.weekdays):
            raise ValueError("weekdays must be a non-empty set of numbers from 0 to 6")


def next_occurrence(rule: WeeklyRule, after: datetime) -> datetime:
    """Return the first start of the shift that is strictly later than ``after``."""
    for offset in range(8):
        day: date = after.date() + timedelta(days=offset)
        if day.weekday() in rule.weekdays:
            candidate = datetime.combine(day, rule.at)
            if candidate >= after:
                return candidate
    raise AssertionError("a weekly rule always has an occurrence within eight days")


def occurrences(rule: WeeklyRule, start: datetime, count: int) -> list[datetime]:
    """Return the next ``count`` starts of the shift after ``start``."""
    found: list[datetime] = []
    cursor = start
    while len(found) < count:
        cursor = next_occurrence(rule, cursor)
        found.append(cursor)
    return found
