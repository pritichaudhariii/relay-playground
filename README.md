# shiftplan

Small utilities for shift scheduling: parsing durations, working with time intervals,
and expanding weekly recurring shifts.

This repository is the sandbox for [relay](https://github.com/pritichaudhariii/relay).
Its issues are real bug reports against this code, and the pull requests that close
them were written by the relay pipeline (plan, failing test, fix, review) and opened
after a person approved the plan and the final change.

```python
from datetime import datetime, time
from shiftplan import Interval, WeeklyRule, merge, next_occurrence, parse_duration

parse_duration("1h30m")                                  # 90
merge([Interval(540, 630), Interval(600, 720)])          # [Interval(540, 720)]
rule = WeeklyRule(frozenset({0, 3}), time(9, 0))         # Mondays and Thursdays, 09:00
next_occurrence(rule, datetime(2026, 3, 6, 10, 0))       # 2026-03-09 09:00
```

## Development

```bash
pip install -e . pytest
```

```bash
pytest -q
```
