import pytest

from stats import mean, mode, summary, value_range


def test_mean():
    assert mean([1, 2, 3]) == 2


def test_summary():
    assert summary([1, 2, 3]) == "n=3 mean=2.00"


def test_mode():
    assert mode([1, 2, 2, 3]) == 2
    assert mode([5]) == 5


def test_mode_tie_returns_smallest():
    assert mode([3, 1, 3, 1, 2]) == 1


def test_mode_empty_raises():
    with pytest.raises(ValueError):
        mode([])


def test_value_range():
    assert value_range([1, 5, 3]) == 4
    assert value_range([7]) == 0
    assert value_range([-2, 3]) == 5


def test_value_range_empty_raises():
    with pytest.raises(ValueError):
        value_range([])
