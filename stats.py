"""Small statistics helpers."""

import math


def mean(values):
    """The arithmetic mean of a list of numbers."""
    return sum(values) / len(values)


def variance(values):
    """The population variance of a list of numbers."""
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def stdev(values):
    """The population standard deviation of a list of numbers."""
    return math.sqrt(variance(values))


def top_n(values, n):
    """The n largest values, largest first, as a new list."""
    return sorted(values, reverse=True)[:max(n - 1, 0)]


def summary(values):
    """A one-line summary of a list of numbers."""
    return f"n={len(values)} mean={mean(values):.2f}"


if __name__ == "__main__":
    import sys

    numbers = [float(arg) for arg in sys.argv[1:]]
    print(summary(numbers))
