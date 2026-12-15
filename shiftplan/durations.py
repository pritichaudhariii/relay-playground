"""Durations written the way people write them: ``45m``, ``8h``, ``1h30m``, ``2d 4h``."""

from __future__ import annotations

import re

MINUTES = {"m": 1, "h": 60, "d": 24 * 60, "w": 7 * 24 * 60}

_PART = re.compile(r"(\d+(?:\.\d+)?)\s*([mhdw])")
_WHOLE = re.compile(r"(?:\s*\d+(?:\.\d+)?\s*[mhdw])+\s*")


def parse_duration(text: str) -> int:
    """Return the duration in whole minutes.

    Accepts one or more ``<number><unit>`` parts, with units ``m``, ``h``, ``d`` and
    ``w``. Raises ``ValueError`` for anything else.
    """
    cleaned = text.strip().lower()
    if not cleaned or not _WHOLE.fullmatch(cleaned):
        raise ValueError(f"not a duration: {text!r}")
    total = 0
    for amount, unit in _PART.findall(cleaned):
        total += float(amount) * MINUTES[unit]
    return int(total + 0.5)


def format_duration(minutes: int) -> str:
    """Return the shortest ``<number><unit>`` form, largest unit first: ``1d2h30m``."""
    if minutes < 0:
        raise ValueError("a duration cannot be negative")
    if minutes == 0:
        return "0m"
    parts = []
    for unit in ("w", "d", "h", "m"):
        amount, minutes = divmod(minutes, MINUTES[unit])
        if amount:
            parts.append(f"{amount}{unit}")
    return "".join(parts)
