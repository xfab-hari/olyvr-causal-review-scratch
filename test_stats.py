import json

import pytest

from stats import main, mean, summary


def test_mean():
    assert mean([1, 2, 3]) == 2


def test_summary():
    assert summary([1, 2, 3]) == "n=3 mean=2.00"

KEYS = {"event", "ts", "n", "duration_ms", "ok", "error"}


def _lines(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def test_main_without_telemetry_writes_no_file(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("STATS_TELEMETRY_FILE", raising=False)
    monkeypatch.chdir(tmp_path)
    main(["5", "6", "7"])
    assert capsys.readouterr().out == "n=3 mean=6.00\n"
    assert list(tmp_path.iterdir()) == []


def test_main_with_telemetry_writes_one_line(tmp_path, monkeypatch, capsys):
    path = tmp_path / "t.jsonl"
    monkeypatch.setenv("STATS_TELEMETRY_FILE", str(path))
    main(["1", "2", "3"])
    assert capsys.readouterr().out == "n=3 mean=2.00\n"
    [line] = _lines(path)
    assert set(line) == KEYS
    assert line["event"] == "cli_run"
    assert line["n"] == 3
    assert line["ok"] is True
    assert line["error"] is None
    assert isinstance(line["ts"], float)
    assert isinstance(line["duration_ms"], float)


def test_main_telemetry_appends(tmp_path, monkeypatch):
    path = tmp_path / "t.jsonl"
    monkeypatch.setenv("STATS_TELEMETRY_FILE", str(path))
    main(["1"])
    main(["2"])
    assert len(_lines(path)) == 2


def test_main_empty_input_records_failure(tmp_path, monkeypatch):
    path = tmp_path / "t.jsonl"
    monkeypatch.setenv("STATS_TELEMETRY_FILE", str(path))
    with pytest.raises(ZeroDivisionError):
        main([])
    [line] = _lines(path)
    assert line["ok"] is False
    assert line["error"] == "ZeroDivisionError"
    assert line["n"] == 0


def test_main_bad_argument_records_failure(tmp_path, monkeypatch):
    path = tmp_path / "t.jsonl"
    monkeypatch.setenv("STATS_TELEMETRY_FILE", str(path))
    with pytest.raises(ValueError):
        main(["x"])
    [line] = _lines(path)
    assert line["ok"] is False
    assert line["error"] == "ValueError"
    assert line["n"] is None


@pytest.mark.parametrize("target", ["dir", "missing/t.jsonl"])
def test_main_unwritable_telemetry_is_ignored(tmp_path, monkeypatch, capsys, target):
    (tmp_path / "dir").mkdir()
    monkeypatch.setenv("STATS_TELEMETRY_FILE", str(tmp_path / target))
    main(["1", "2", "3"])
    assert capsys.readouterr().out == "n=3 mean=2.00\n"
    with pytest.raises(ZeroDivisionError):
        main([])


def test_main_telemetry_never_records_values(tmp_path, monkeypatch):
    path = tmp_path / "t.jsonl"
    monkeypatch.setenv("STATS_TELEMETRY_FILE", str(path))
    main(["123.456", "789.25"])
    text = path.read_text()
    assert "123.456" not in text
    assert "789.25" not in text
    assert "456.353" not in text
