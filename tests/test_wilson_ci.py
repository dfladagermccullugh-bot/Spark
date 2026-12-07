"""Wilson intervals behind `spark backtest --ci`."""

import os
import re
import subprocess
from datetime import datetime, timedelta, timezone

import pytest
from typer.testing import CliRunner

from spark.cli import app
from spark.core.backtest import _pct, analyze_repo, read_commit_times, summarize, wilson_interval

runner = CliRunner()
T0 = datetime(2020, 1, 1, tzinfo=timezone.utc)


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


# Pooled table lines of the default output, captured before --ci existed.
GOLDEN_POOLED = [
    "| Pooled x2 floor 0h | 7 | 3 | 3 | 1.00 | 0 | 0 | 0 | 3 | 0 | 0% (0/3) | 0% (0/3) "
    "| 100% (3/3) | 0 | 48.0 |",
    "| Pooled x2 floor 12h | 7 | 3 | 3 | 1.00 | 0 | 0 | 0 | 3 | 0 | 0% (0/3) | 0% (0/3) "
    "| 100% (3/3) | 0 | 48.0 |",
]


def _run(repo, *extra):
    res = runner.invoke(app, ["backtest", str(repo), *extra, "--as-of", "2020-06-01"])
    assert res.exit_code == 0, res.output
    return res.stdout


def test_wilson_values():
    lo, hi = wilson_interval(12, 22)
    assert lo == pytest.approx(0.3466, abs=1e-3)
    assert hi == pytest.approx(0.7308, abs=1e-3)
    lo, hi = wilson_interval(0, 10)
    assert lo == 0.0
    assert hi == pytest.approx(0.2775, abs=1e-3)
    lo, hi = wilson_interval(10, 10)
    assert hi == 1.0
    assert lo == pytest.approx(0.7225, abs=1e-3)
    assert wilson_interval(0, 0) is None
    with pytest.raises(ValueError):
        wilson_interval(3, 2)


def test_pct_ci():
    assert _pct(12, 22, 12 / 22, ci=True) == "55% (12/22) [35-73%]"
    assert _pct(0, 0, None, ci=True) == "n/a"
    assert _pct(12, 22, 12 / 22) == "55% (12/22)"


def test_default_output_unchanged(tmp_path):
    repo = tmp_path / "repo"
    _make_repo(repo, [0, 1, 2, 3, 20, 21, 60])
    out = _run(repo, "--min-hours", "0", "12")
    lines = out.splitlines()
    for g in GOLDEN_POOLED:
        assert g in lines
    assert "[" not in "".join(ln for ln in lines if ln.startswith("| "))
    assert "Brackets:" not in out
    assert "--ci" not in out


def test_ci_flag_cli(tmp_path):
    repo = tmp_path / "repo"
    _make_repo(repo, [0, 1, 2, 3, 20, 21, 60])
    base = _run(repo, "--multiplier", "2", "4", "--min-hours", "0", "12")
    out = _run(repo, "--multiplier", "2", "4", "--min-hours", "0", "12", "--ci")
    assert re.search(r"Reproduce: `.* --ci --as-of 2020-06-01`", out)
    assert "Brackets: Wilson 95% score interval" in out

    def row(text):
        return next(ln for ln in text.splitlines() if ln.startswith("| Pooled x2 floor 12h"))

    assert "[" in row(out)
    assert re.sub(r" \[\d+-\d+%\]", "", row(out)) == row(base)

    # one cell checked against a direct library call
    end = datetime(2020, 6, 1, tzinfo=timezone.utc)
    summ = summarize([analyze_repo("repo", read_commit_times(repo), 2.0, end, 12.0)])
    k, n = summ["counts"]["real_stall"], summ["resolved"]
    lo, hi = wilson_interval(k, n)
    assert f"({k}/{n}) [{lo * 100:.0f}-{hi * 100:.0f}%]" in row(out)
