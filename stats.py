"""Small statistics helpers."""

import math


def mean(values):
    """The arithmetic mean of a list of numbers."""
    return sum(values) / len(values)


def percentile(values, p):
    """The p-th percentile (0 to 100) of a list of numbers, by linear interpolation."""
    if not values:
        raise ValueError("percentile of empty list")
    if p < 0 or p > 100:
        raise ValueError("p must be between 0 and 100")
    s = sorted(values)
    k = (len(s) - 1) * p / 100
    lo = math.floor(k)
    hi = math.ceil(k)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


def median(values):
    """The median of a list of numbers."""
    return percentile(values, 50)


def summary(values):
    """A one-line summary of a list of numbers."""
    return (
        f"n={len(values)} mean={mean(values):.2f} "
        f"median={median(values):.2f} p90={percentile(values, 90):.2f}"
    )


if __name__ == "__main__":
    import sys

    numbers = [float(arg) for arg in sys.argv[1:]]
    print(summary(numbers))
