"""Small statistics helpers."""

import json
import os
import sys
import time


def mean(values):
    """The arithmetic mean of a list of numbers."""
    return sum(values) / len(values)


def summary(values):
    """A one-line summary of a list of numbers."""
    return f"n={len(values)} mean={mean(values):.2f}"


def main(argv):
    """Print a summary of the numbers in argv, recording opt-in local telemetry."""
    start = time.perf_counter()
    n = None
    error = None
    try:
        numbers = [float(arg) for arg in argv]
        n = len(numbers)
        print(summary(numbers))
    except BaseException as exc:
        error = type(exc).__name__
        raise
    finally:
        _record_run(n, (time.perf_counter() - start) * 1000, error)


def _record_run(n, duration_ms, error):
    """Append one usage event to $STATS_TELEMETRY_FILE, if set. Never records the values."""
    path = os.environ.get("STATS_TELEMETRY_FILE")
    if not path:
        return
    event = {
        "event": "cli_run",
        "ts": time.time(),
        "n": n,
        "duration_ms": duration_ms,
        "ok": error is None,
        "error": error,
    }
    try:
        with open(path, "a") as f:
            f.write(json.dumps(event) + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main(sys.argv[1:])
