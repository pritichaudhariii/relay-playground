import pytest
from shiftplan import Interval, merge

def test_merge_combines_back_to_back_intervals():
    assert merge([Interval(540, 600), Interval(600, 660)]) == [Interval(540, 660)]
