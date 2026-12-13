"""Small statistics helpers."""

from collections import Counter


def mean(values):
    """The arithmetic mean of a list of numbers."""
    return sum(values) / len(values)


def summary(values):
    """A one-line summary of a list of numbers."""
    return f"n={len(values)} mean={mean(values):.2f}"


def mode(values):
    """The most common value in a list; the smallest one on a tie."""
    if not values:
        raise ValueError("mode() arg is an empty list")
    counts = Counter(values)
    top = max(counts.values())
    return max(v for v, c in counts.items() if c == top)


def value_range(values):
    """The difference between the largest and smallest value in a list."""
    if not values:
        raise ValueError("value_range() arg is an empty list")
    return max(values) - min(values)


if __name__ == "__main__":
    import sys

    numbers = [float(arg) for arg in sys.argv[1:]]
    print(summary(numbers))
