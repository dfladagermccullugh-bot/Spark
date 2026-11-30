"""Minimum stall threshold (floor): detector, replay and the backtest CLI."""

import json
import os
import subprocess
from datetime import datetime, timedelta, timezone

from typer.testing import CliRunner

from spark.cli import app
from spark.core.backtest import (
    analyze_repo,
    read_commit_times,
    replay,
    run_backtest,
    summarize,
)
from spark.core.stall_detector import check_project_stall, stall_threshold
from spark.db.connection import get_session, init_db
from spark.db.models import Project, ProjectStatus

runner = CliRunner()
T0 = datetime(2020, 1, 1, tzinfo=timezone.utc)


def _ts(*gaps_h):
    out = [T0]
    for g in gaps_h:
        out.append(out[-1] + timedelta(hours=g))
    return out


def _git(repo, *args, date="2020-01-01T00:00:00+0000"):
    e = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date}
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, env=e)


def _make_repo(path, days):
    path.mkdir()
    _git(path, "init", "-q")
    _git(path, "config", "user.email", "a@b.c")
    _git(path, "config", "user.name", "T")
    for i, d in enumerate(days):
        (path / f"f{i}").write_text(str(i))
        _git(path, "add", ".")
        day = T0 + timedelta(days=d)
        _git(path, "commit", "-q", "-m", f"c{i}", date=day.strftime("%Y-%m-%dT%H:%M:%S+0000"))


def _project(tmp_path, avg, hours_ago):
    if not (tmp_path / "t.db").exists():
        init_db(tmp_path / "t.db")
    with get_session() as s:
        p = Project(
            name="p", local_path=f"/tmp/p-{os.urandom(4).hex()}", status=ProjectStatus.ACTIVE.value,
            last_activity_at=datetime.utcnow() - timedelta(hours=hours_ago),
            activity_baseline={"avg_commit_gap_hours": avg},
        )
        s.add(p)
        s.flush()
        return p.id


def test_stall_threshold_unit():
    assert stall_threshold(4.0, 2.0) == 8.0
    assert stall_threshold(4.0, 2.0, 0.0) == 8.0
    assert stall_threshold(0.0, 2.0, 12) == 12
    assert stall_threshold(10.0, 2.0, 12) == 20.0
    assert stall_threshold(6.0, 2.0, 12) == 12


def test_floor_applies_when_baseline_is_zero(tmp_path):
    pid = _project(tmp_path, 0.0, 5)
    assert not check_project_stall(pid, 2.0, 12.0).is_stalled
    assert check_project_stall(pid, 2.0, 0.0).is_stalled  # old behaviour
    pid2 = _project(tmp_path, 0.0, 13)
    assert check_project_stall(pid2, 2.0, 12.0).is_stalled


def test_floor_ignored_when_multiplied_gap_is_larger(tmp_path):
    pid = _project(tmp_path, 10.0, 30)
    r = check_project_stall(pid, 2.0, 12.0)
    assert r.is_stalled
    assert r.reason == "30.0h since last activity vs 20.0h threshold (10.0h avg * 2.0x)"


def test_reason_mentions_floor(tmp_path):
    pid = _project(tmp_path, 0.0, 13)
    r = check_project_stall(pid, 2.0, 12.0)
    assert "floor 12h applied" in r.reason
    assert "vs 12.0h threshold" in r.reason


# Captured from the unmodified replay() before min_hours existed.
BURSTY = _ts(0.5, 0.5, 0.5, 0.5, 30, 0.2, 0.2, 0.2, 50, 1, 1, 1, 100)
BURSTY_END = BURSTY[-1] + timedelta(hours=400)
EXPECTED_OLD = [
    ("2020-01-01T02:00:00+00:00", 1.0, "resumed_7d"),
    ("2020-01-02T08:36:00+00:00", 8.2, "resumed_7d"),
    ("2020-01-04T13:36:00+00:00", 14.2, "resumed_7d"),
    ("2020-01-08T17:36:00+00:00", 28.6, "real_stall"),
]


def _sig(alerts):
    return [(a.last_commit.isoformat(), round(a.hours_to_alert, 4), a.label) for a in alerts]


def test_replay_floor_zero_equals_old_behaviour():
    old, missed = replay(BURSTY, 2, BURSTY_END)
    assert (_sig(old), missed) == (EXPECTED_OLD, 0)
    zero, zmissed = replay(BURSTY, 2, BURSTY_END, min_hours=0)
    assert _sig(zero) == EXPECTED_OLD and zmissed == 0


def test_floor_reduces_alerts_on_zero_baseline_history():
    ts = _ts(0.02, 0.02, 0.02, 0.02, 3, 0.02, 0.02, 40)
    base, _ = replay(ts, 2, ts[-1] + timedelta(hours=400))
    floored, _ = replay(ts, 2, ts[-1] + timedelta(hours=400), min_hours=12)
    assert len(floored) < len(base)
    assert all(a.hours_to_alert >= 12 for a in floored)


def test_cli_floor_list_and_default(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    repo = tmp_path / "demo"
    _make_repo(repo, [0, 1, 2, 3, 20, 21, 60])
    js = tmp_path / "o.json"
    r = runner.invoke(app, ["backtest", str(repo), "--min-hours", "0", "12", "24",
                            "--as-of", "2020-06-01", "--json", str(js)])
    assert r.exit_code == 0, r.output
    data = json.loads(js.read_text())
    assert data["min_hours"] == ["0", "12", "24"]
    assert "Minimum threshold floors (h): 0, 12, 24" in r.output

    r = runner.invoke(app, ["backtest", str(repo), "--multiplier", "2", "4",
                            "--min-hours", "0", "12", "--as-of", "2020-06-01",
                            "--json", str(js)])
    assert r.exit_code == 0, r.output
    data = json.loads(js.read_text())
    assert set(data["pooled"]) == {"2/0", "2/12", "4/0", "4/12"}
    assert data["multipliers"] == ["2", "4"] and data["min_hours"] == ["0", "12"]
    assert data["settings"][1] == ["2/12", "x2 floor 12h"]

    r = runner.invoke(app, ["backtest", str(repo), "--as-of", "2020-06-01", "--json", str(js)])
    data = json.loads(js.read_text())
    assert "min_hours" not in data and "settings" not in data
    assert set(data["pooled"]) == {"2"}
    assert "--min-hours" not in r.output


def test_floor_raises_short_thresholds_and_drops_alerts():
    base, _ = replay(BURSTY, 2, BURSTY_END)
    floored, _ = replay(BURSTY, 2, BURSTY_END, min_hours=12)
    assert [a.hours_to_alert for a in base] == [1.0, 8.2, 14.2, 28.6]
    assert [a.hours_to_alert for a in floored] == [12.0, 12.0, 14.2, 28.6]
    high, _ = replay(BURSTY, 2, BURSTY_END, min_hours=40)  # the 30h silence no longer alerts
    assert len(high) < len(base)
    assert all(a.hours_to_alert >= 40 for a in high)


def test_run_backtest_cells_match_direct_analysis(tmp_path):
    repo = tmp_path / "demo"
    gaps_h = [0.5, 0.5, 0.5, 0.5, 30, 0.2, 0.2, 0.2, 50, 1, 1, 1, 100, 10, 10, 10, 60, 200]
    hours = [0.0]
    for g in gaps_h:
        hours.append(hours[-1] + g)
    _make_repo(repo, [h / 24 for h in hours])
    end = datetime(2021, 1, 1, tzinfo=timezone.utc)
    report = run_backtest([str(repo)], [2, 4], False, end, [0.0, 12.0])
    ts = read_commit_times(repo)
    cells = {}
    for key, m, h in [("2/0", 2, 0.0), ("2/12", 2, 12.0), ("4/0", 4, 0.0), ("4/12", 4, 12.0)]:
        cells[key] = summarize([analyze_repo("demo", ts, m, end, h)])
        assert report["pooled"][key] == cells[key], key
    # the cells must be distinguishable, so a swapped or shifted setting would fail
    assert cells["2/12"] != cells["4/0"] and cells["2/0"] != cells["2/12"]
    assert cells["2/12"] != cells["4/12"]
