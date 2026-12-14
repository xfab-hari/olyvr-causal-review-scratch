"""Small statistics helpers."""

import statistics


def mean(values):
    """The arithmetic mean of a list of numbers."""
    return sum(values) / len(values)


def median(values):
    """The median of a list of numbers."""
    return statistics.median(values)


def summary(values):
    """A one-line summary of a list of numbers."""
    return f"n={len(values)} mean={mean(values):.2f}"


if __name__ == "__main__":
    import sys

    numbers = [float(arg) for arg in sys.argv[1:]]
    print(summary(numbers))
