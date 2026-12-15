"""Half-open time intervals ``[start, end)`` measured in minutes from midnight."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Interval:
    start: int
    end: int

    def __post_init__(self) -> None:
        if self.end <= self.start:
            raise ValueError(f"an interval must end after it starts: {self.start}-{self.end}")

    @property
    def minutes(self) -> int:
        return self.end - self.start

    def overlaps(self, other: Interval) -> bool:
        return self.start < other.end and other.start < self.end


def merge(intervals: list[Interval]) -> list[Interval]:
    """Combine intervals into the smallest sorted list that covers the same time.

    Intervals that overlap, and intervals where one ends exactly when the next begins,
    become a single interval.
    """
    merged: list[Interval] = []
    for interval in sorted(intervals):
        if merged and interval.start <= merged[-1].end:
            last = merged.pop()
            merged.append(Interval(last.start, max(last.end, interval.end)))
        else:
            merged.append(interval)
    return merged


def subtract(base: Interval, busy: list[Interval]) -> list[Interval]:
    """Return the parts of ``base`` not covered by any interval in ``busy``."""
    free: list[Interval] = []
    cursor = base.start
    for interval in merge([b for b in busy if b.overlaps(base)]):
        if interval.start > cursor:
            free.append(Interval(cursor, interval.start))
        cursor = max(cursor, interval.end)
    if cursor < base.end:
        free.append(Interval(cursor, base.end))
    return free


def total_minutes(intervals: list[Interval]) -> int:
    """Total time covered, counting overlapping time once."""
    return sum(interval.minutes for interval in merge(intervals))
