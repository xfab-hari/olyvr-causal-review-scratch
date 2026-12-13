"""Small statistics helpers."""

import statistics


def mean(values):
    """The arithmetic mean of a list of numbers."""
    return sum(values) / len(values)


def mode(values):
    """The most common value in a list; the first one wins a tie."""
    return statistics.mode(values)


def value_range(values):
    """The difference between the largest and smallest value."""
    return max(values) - min(values)


def summary(values):
    """A one-line summary of a list of numbers."""
    return f"n={len(values)} mean={mean(values):.2f}"


if __name__ == "__main__":
    import sys

    numbers = [float(arg) for arg in sys.argv[1:]]
    print(summary(numbers))
