import pytest

from stats import mean, median, summary


def test_mean():
    assert mean([1, 2, 3]) == 2


def test_mean_empty_raises():
    with pytest.raises(ValueError):
        mean([])


def test_summary_empty_raises():
    with pytest.raises(ValueError):
        summary([])


def test_summary():
    assert summary([1, 2, 3]) == "n=3 mean=2.00"


def test_median_odd():
    assert median([3, 1, 2]) == 2


def test_median_even():
    assert median([4, 1, 3, 2]) == 2.5


def test_median_single():
    result = median([5])
    assert result == 5.0
    assert isinstance(result, float)


def test_median_empty_raises():
    with pytest.raises(ValueError):
        median([])


def test_median_nan_raises():
    with pytest.raises(ValueError):
        median([1, 2, float("nan")])
    with pytest.raises(ValueError):
        median([float("nan"), 1, 2])


def test_median_does_not_mutate():
    xs = [3, 1, 2]
    median(xs)
    assert xs == [3, 1, 2]
