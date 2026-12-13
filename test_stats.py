import pytest

from stats import mean, mode, summary, value_range


def test_mean():
    assert mean([1, 2, 3]) == 2


def test_mode():
    assert mode([1, 2, 2, 3]) == 2


def test_mode_tie_smallest_wins():
    assert mode([3, 1, 3, 1]) == 1


def test_mode_single():
    assert mode([5]) == 5


def test_mode_empty():
    with pytest.raises(ValueError):
        mode([])


def test_value_range():
    assert value_range([1, 5, 3]) == 4


def test_value_range_single():
    assert value_range([7]) == 0


def test_value_range_negative():
    assert value_range([-2, 3]) == 5


def test_value_range_empty():
    with pytest.raises(ValueError):
        value_range([])


def test_summary():
    assert summary([1, 2, 3]) == "n=3 mean=2.00 mode=1.00 range=2.00"
