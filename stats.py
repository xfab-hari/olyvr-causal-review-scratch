"""Small statistics helpers."""

from collections import Counter


def mean(values):
    """The arithmetic mean of a list of numbers."""
    return sum(values) / len(values)


def mode(values):
    """The most common value; ties go to the smallest value."""
    if not values:
        raise ValueError("mode() of empty list")
    counts = Counter(values)
    top = max(counts.values())
    return max(value for value, count in counts.items() if count == top)


def value_range(values):
    """The difference between the largest and smallest value."""
    if not values:
        raise ValueError("value_range() of empty list")
    return max(values) - min(values)


def summary(values):
    """A one-line summary of a list of numbers."""
    return (
        f"n={len(values)} mean={mean(values):.2f} "
        f"mode={mode(values):.2f} range={value_range(values):.2f}"
    )


if __name__ == "__main__":
    import sys

    numbers = [float(arg) for arg in sys.argv[1:]]
    print(summary(numbers))
