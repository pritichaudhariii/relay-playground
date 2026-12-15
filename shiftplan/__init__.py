"""shiftplan: small utilities for shift scheduling."""

from shiftplan.durations import format_duration, parse_duration
from shiftplan.intervals import Interval, merge, subtract, total_minutes
from shiftplan.recurrence import WeeklyRule, next_occurrence, occurrences

__all__ = [
    "Interval",
    "WeeklyRule",
    "format_duration",
    "merge",
    "next_occurrence",
    "occurrences",
    "parse_duration",
    "subtract",
    "total_minutes",
]
