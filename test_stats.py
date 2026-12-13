from stats import mean, summary


def test_mean():
    assert mean([1, 2, 3]) == 2


def test_summary():
    assert summary([1, 2, 3]) == "n=3 mean=2.00"
