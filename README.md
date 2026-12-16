# stats

Run: `python stats.py 1 2 3`. Test: `python -m pytest`.

Telemetry (opt-in, local only): set `STATS_TELEMETRY_FILE=<path>` to append one JSON line per CLI run to that file. It records only the count of numbers, the duration and the outcome, never the values.
