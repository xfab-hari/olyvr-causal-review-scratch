import pytest

from stats import mean, median, percentile, summary


def test_mean():
    assert mean([1, 2, 3]) == 2


def test_median_odd():
    assert median([1, 2, 3]) == 2


def test_median_even():
    assert median([1, 2, 3, 4]) == 2.5


def test_median_unsorted():
    assert median([3, 1, 2]) == 2


def test_median_single():
    assert median([5]) == 5


def test_median_empty():
    with pytest.raises(ValueError):
        median([])


def test_median_does_not_mutate():
    values = [3, 1, 2]
    median(values)
    assert values == [3, 1, 2]


def test_percentile_bounds():
    assert percentile([1, 2, 3, 4], 0) == 1
    assert percentile([1, 2, 3, 4], 100) == 4


def test_percentile_interpolation():
    assert percentile([1, 2, 3, 4], 50) == 2.5
    assert percentile([1, 2, 3, 4], 25) == 1.75
    assert percentile([1, 2, 3], 90) == pytest.approx(2.8)


def test_percentile_single():
    assert percentile([7], 30) == 7


def test_percentile_unsorted():
    assert percentile([4, 2, 1, 3], 25) == percentile([1, 2, 3, 4], 25)


def test_percentile_does_not_mutate():
    values = [3, 1, 2]
    percentile(values, 90)
    assert values == [3, 1, 2]


def test_percentile_empty():
    with pytest.raises(ValueError):
        percentile([], 50)


def test_percentile_p_out_of_range():
    with pytest.raises(ValueError):
        percentile([1, 2, 3], -1)
    with pytest.raises(ValueError):
        percentile([1, 2, 3], 101)


def test_summary():
    assert summary([1, 2, 3]) == "n=3 mean=2.00 median=2.00 p90=2.80"
