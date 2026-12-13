import pytest

from stats import mean, stdev, summary, top_n, variance


def test_mean():
    assert mean([1, 2, 3]) == 2


def test_summary():
    assert summary([1, 2, 3]) == "n=3 mean=2.00"


def test_variance():
    assert variance([1, 2, 3, 4]) == 1.25
    assert variance([2, 2, 2]) == 0
    assert variance([5]) == 0


def test_stdev():
    assert stdev([2, 4, 4, 4, 5, 5, 7, 9]) == pytest.approx(2.0)
    assert stdev([5]) == 0


def test_variance_stdev_empty():
    with pytest.raises(ZeroDivisionError):
        variance([])
    with pytest.raises(ZeroDivisionError):
        stdev([])


def test_top_n():
    assert top_n([3, 1, 4, 1, 5], 3) == [5, 4, 3]
    assert top_n([1, 1, 2], 2) == [2, 1]


def test_top_n_edges():
    assert top_n([3, 1, 2], 0) == []
    assert top_n([3, 1, 2], -1) == []
    assert top_n([3, 1, 2], 10) == [3, 2, 1]
    assert top_n([], 3) == []


def test_top_n_no_mutation():
    values = [3, 1, 4, 1, 5]
    top_n(values, 3)
    assert values == [3, 1, 4, 1, 5]
