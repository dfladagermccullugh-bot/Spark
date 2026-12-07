# Spark demo: one real pass on a real, stalled portfolio

## The problem
Solo builders and indie hackers juggle many side projects and lose momentum *silently*. Nobody
notices when a project goes quiet, least of all you. Reminder apps nag on a fixed schedule with
no idea what the project is. Spark watches your git history, learns **your own** rhythm per
project, notices when a project goes quiet relative to that rhythm, and sends **one specific,
context-aware next step** drawn from the repo (README, recent commits, file tree).

## Who has it
Anyone with more side projects than weekly hours: indie hackers, solo founders, open-source
maintainers, hobbyists with a graveyard of half-built repos.

## The scenario
Spark is pointed at the owner's real GitHub portfolio (`dfladagermccullugh-bot`:
Kaban-Plus-Ultra, ThoughStream, MCP-Bridge-Dashboard). Each was last touched 6-7 months ago, so
they are genuine stalls rather than staged ones.

Spark itself was a victim of the same failure mode: it ran for ~5 months against a retired
model and failed *silently*, so no nudges went out and nobody noticed. The fix on this branch is
**loud failures** (errors logged, owner alerted once, non-zero CLI exits) plus `spark doctor
--live` to verify the model before you trust the agent. The demo exercises both.

## Run it
```bash
python -m venv .venv && .venv/bin/pip install -e ".[dev]"   # once
bash scripts/demo.sh                                            # claude-cli backend (needs `claude` logged in)
# or with an API key:
SPARK_LLM_BACKEND=anthropic SPARK_ANTHROPIC_API_KEY=sk-... bash scripts/demo.sh
```
The script uses an isolated data dir (`/tmp/spark-demo`, override with `SPARK_DEMO_DIR`), clones
the repos if absent, forces `SPARK_DRY_RUN=true` and blanks the Telegram credentials, so nothing
can be sent. Steps: `spark doctor --live`, `spark init` x3, `spark status`,
`spark check --dry-run --force`. `check` is one pass of the daemon loop (collect, baselines,
stalls, nudge, deliver); `--force` skips quiet hours and nudge rate limits so it runs any time.

## Real output
Full capture: [`docs/demo-output.txt`](docs/demo-output.txt).

```
=== spark status ===
│ Kaban-Plus-Ultra     │ active │ 183d ago │ ~2h │ 0 │
│ ThoughStream         │ active │ 200d ago │ ~4h │ 0 │
│ MCP-Bridge-Dashboard │ active │ 220d ago │ ~1h │ 0 │

=== spark check --dry-run --force ===
│ MCP-Bridge-Dashboard │ 5278 │ 1.4 │ 1.00 │     (project, hours since activity,
│ Kaban-Plus-Ultra     │ 4402 │ 1.9 │ 1.00 │      baseline gap in hours, confidence)
│ ThoughStream         │ 4807 │ 3.8 │ 1.00 │
```
- **status**: rhythm (`~2h`) is the typical gap between commits *while the project was active*,
  learned from real history; "183d ago" is how long it has been quiet.
- **check**: a project is stalled when silence exceeds `baseline gap x multiplier` (default 2x).
  Here silence is thousands of hours against a 1-4h rhythm, so confidence is capped at 1.00. The
  top stall gets a nudge, written by Claude from that repo's own files and git log, then
  delivered through the dry-run adapter (printed and appended to `dry_run_messages.log`).

The nudge Claude (`claude-sonnet-5-5`, via the `claude-cli` backend) wrote for the top stall,
captured Nov 15, 2026 and delivered only to the dry-run log:

> Been thinking about that `--log-driver none` fix. It solves the stdio timeout, but it also
> means you're blind when a server crashes on startup. What if buildEngine ran a quick smoke test
> right after the build: spin up the container, send a JSON-RPC `initialize`, and only write the
> config entry if it answers?
>
> That gets you to real one-click, because "installed" would mean "verified working" instead of
> "image built." And if the handshake fails, you can show the stderr in BuildModal.tsx instead of
> leaving the user to find out in Claude Desktop.

Why it's a good demo: every detail is grounded in the repo. `--log-driver none` is the real last
functional commit (`a38a16c Fix MCP server timeout: add --log-driver none...`), and `buildEngine.ts`
and `BuildModal.tsx` are real files. The suggestion ties straight back to the project's stated goal
("one-click MCP server install working end to end"). A reminder app would have said "You haven't
committed in 220 days."

## Mocked vs real
| Part | Status |
|---|---|
| Git history, activity events, rhythm baselines, stall detection | **Real** (cloned repos) |
| Claude call (nudge generation, `doctor --live`) | **Real** (`claude-sonnet-5-5`; `doctor --live` round-trip 1.6s) |
| Delivery | **Dry-run**: printed and logged, never sent to Telegram |
| Project descriptions/goals | Written by hand in the script |
| Tests | Offline, LLM mocked (`pytest`) |

## Bugs the demo surfaced and fixed
- Rhythm baseline fell back to a meaningless 24h default for any project stalled > 30 days
  (the lookback window is now anchored to the last commit).
- Nudge generation crashed with `DetachedInstanceError` reading the project path after its DB
  session closed.
- `claude` CLI failures printed truncated JSON; they now show the actual message.

## Backtest: is Spark's stall alarm trustworthy?

`spark backtest` replays the production stall rule (`round(avg_gap, 1) * multiplier`, strict `>`)
over real git history: for every silence between commits it recomputes the baseline as it was at
that moment, fires an alert once the threshold is crossed, and labels what happened next. No DB,
network or LLM is involved, so the numbers are reproducible. As-of date: 2026-11-23 (UTC).

Commands (full per-repo tables are in `docs/backtest-2026-11.md` and
`docs/backtest-2026-11-all-branches.md`):

```
spark backtest /workspace/spark-backtest-repos/* --multiplier 2 4 8 --as-of 2026-11-23 --out docs/backtest-2026-11.md
spark backtest /workspace/spark-backtest-repos/* --multiplier 2 4 8 --as-of 2026-11-23 --all-branches --out docs/backtest-2026-11-all-branches.md
```

Default checkout:

| Setting | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pooled x2 | 396 | 18 | 61 | 3.39 | 44 | 0 | 1 | 12 | 4 | 77% (44/57) | 77% (44/57) | 21% (12/57) | 0 | 0.6 |
| Pooled x4 | 396 | 18 | 45 | 2.50 | 28 | 0 | 1 | 12 | 4 | 68% (28/41) | 68% (28/41) | 29% (12/41) | 0 | 1.2 |
| Pooled x8 | 396 | 18 | 39 | 2.17 | 23 | 0 | 1 | 12 | 3 | 64% (23/36) | 64% (23/36) | 33% (12/36) | 0 | 2.4 |

All branches (`git log --all`):

| Setting | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pooled x2 | 441 | 18 | 71 | 3.94 | 54 | 0 | 1 | 12 | 4 | 81% (54/67) | 81% (54/67) | 18% (12/67) | 0 | 0.4 |
| Pooled x4 | 441 | 18 | 55 | 3.06 | 38 | 0 | 1 | 12 | 4 | 75% (38/51) | 75% (38/51) | 24% (12/51) | 0 | 1.2 |
| Pooled x8 | 441 | 18 | 47 | 2.61 | 30 | 0 | 1 | 12 | 4 | 70% (30/43) | 70% (30/43) | 28% (12/43) | 0 | 2.4 |

Labels (what the author did after the alert): `resumed_24h`, `resumed_7d` (24h to 7d),
`resumed_14d` (7 to 14d), `real_stall` (no commit for 14d+), `censored` (still inside the 14-day
window at the as-of date; excluded from every share). Shares are `k/n` over non-censored alerts.

### Honest reading

- Volume is high at the current default (x2): 61 alerts over 18 active weeks (3.39 per active
  week) on the default checkout, and only 21% (12/57) of resolved alerts were followed by a real
  stall. Most alerts (77%) are followed by a commit within 24h, i.e. a nudge that was not needed.
- Raising the multiplier removes false alarms without losing real stalls: the 12 real stalls
  are found at x2, x4 and x8, and nothing was missed (missed = 0). Alerts drop 61 to 45 to 39, and
  precision rises 21% to 29% to 33%. On this data x8 is the best-supported choice of the three,
  but even there two thirds of resolved alerts are not real stalls.
- The median alert threshold is only 0.6h to 2.4h, because commits come in bursts and the baseline
  gap is tiny. A "stall" alarm at that scale mostly measures a lunch break, which suggests the
  baseline (not only the multiplier) deserves a look. I did not change the default.
- `all-branches` adds commits (441 vs 396) and more alerts, but the same 12 real stalls.

### Caveats

- Small, uneven sample: 2 to 140 commits per repo, 11 repos, 18 active weeks pooled; one repo
  (Verity) has about a third of the commits.
- Default branches are often squash-merged, so the default-checkout history under-counts real
  working rhythm; `--all-branches` is the closer view but includes unmerged work.
- Results depend on the as-of date: trailing silences are judged up to 2026-11-23, and later
  runs would turn some `censored` alerts into `real_stall` or resumed ones.
- Commits only: the running daemon also resets the stall clock on file edits (the file watcher sets
  `last_activity_at`), so for someone running the watcher the backtest over-counts alerts.
- Edge case the data exposed: for very bursty repos `round(avg_gap, 1)` rounds to 0.0h, so the
  threshold is 0 and production would call any pause a stall (median 0.0h to alert for
  everyday_watcher, and Spark with `--all-branches`, in the per-repo tables). A minimum baseline
  is the obvious follow-up; addressed in [Minimum threshold](#minimum-threshold) below.
- `resumed_14d` (return 7 to 14 days after the alert) is my addition to the original four
  labels, so every alert gets exactly one label.

## Minimum threshold

The backtest showed the threshold collapsing to ~0h for bursty repos, so the stall rule is now
`threshold = max(avg_gap * multiplier, stall_min_hours)`. Sweep (as-of 2026-11-23, default
checkouts), full tables in `docs/backtest-floor-2026-11.md`:

```
.venv/bin/python -m spark backtest /workspace/spark-backtest-repos/* --multiplier 2 4 8 --min-hours 0 6 12 24 48 --as-of 2026-11-23 --out docs/backtest-floor-2026-11.md
```

| Setting | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pooled x2 floor 0h | 396 | 18 | 61 | 3.39 | 44 | 0 | 1 | 12 | 4 | 77% (44/57) | 77% (44/57) | 21% (12/57) | 0 | 0.6 |
| Pooled x2 floor 6h | 396 | 18 | 29 | 1.61 | 12 | 0 | 1 | 12 | 4 | 48% (12/25) | 48% (12/25) | 48% (12/25) | 0 | 6.0 |
| Pooled x2 floor 12h | 396 | 18 | 25 | 1.39 | 9 | 0 | 1 | 12 | 3 | 41% (9/22) | 41% (9/22) | 55% (12/22) | 0 | 12.0 |
| Pooled x2 floor 24h | 396 | 18 | 16 | 0.89 | 0 | 0 | 2 | 11 | 3 | 0% (0/13) | 0% (0/13) | 85% (11/13) | 0 | 24.0 |
| Pooled x2 floor 48h | 396 | 18 | 16 | 0.89 | 0 | 0 | 2 | 11 | 3 | 0% (0/13) | 0% (0/13) | 85% (11/13) | 0 | 48.0 |
| Pooled x4 floor 12h | 396 | 18 | 25 | 1.39 | 9 | 0 | 1 | 12 | 3 | 41% (9/22) | 41% (9/22) | 55% (12/22) | 0 | 12.0 |
| Pooled x8 floor 12h | 396 | 18 | 24 | 1.33 | 9 | 0 | 1 | 12 | 2 | 41% (9/22) | 41% (9/22) | 55% (12/22) | 0 | 12.0 |

**Rule (x2 rows):** keep floors where `missed == 0` and the `real_stall` count is not lower than at
floor 0 (a later alert can turn a real stall into `resumed_14d` without counting as missed); of
those take the best real-stall precision (exact k/n comparison), the smaller floor on a tie.
Floors 24h and 48h lose one real stall (12 to 11) so they are out; of 0/6/12h, 12h has the best
precision (12/22 = 55%), so `stall_min_hours = 12`. The multiplier stays 2.0. Cost: 12h also
suppresses the quick-return alerts (resumed_24h drops from 44 to 9) and alerts per active week
fall from 3.39 to 1.39.

Caveats: small histories (396 commits, 18 active weeks pooled); squash-merged default branches;
commits only (the daemon's file watcher also resets the clock, so production alerts less);
results depend on the as-of date; and "misses no real stall" is read conservatively as above.
Side effect: a project whose baseline rounds to 0.0h used to get confidence 0.0 even when stalled
(the `threshold > 0` guard in `stall_detector.py`); with the 12h floor it now gets a real
confidence value, so downstream nudge logic sees a non-zero confidence for those projects.

The all-branches floor sweep was not run.

## Held-out check (12 unseen repos)

The 12h floor was chosen on the same 11 repos it was measured on. Hypotheses and analysis were
written down before scoring in
[`docs/holdout-preregistration-2026-12.md`](docs/holdout-preregistration-2026-12.md) (repo list:
`docs/holdout-repos-2026-12.json`). Full tables: `docs/backtest-holdout-2026-12.md`.

```
.venv/bin/python -m spark backtest /workspace/spark-holdout-repos/* --multiplier 2 --min-hours 0 6 12 24 48 --as-of 2026-12-06 --ci --out docs/backtest-holdout-2026-12.md
.venv/bin/python -m spark backtest /workspace/spark-backtest-repos/* --multiplier 2 --min-hours 0 6 12 24 48 --as-of 2026-11-23 --ci --out docs/backtest-floor-2026-11-ci.md
```

Held-out (12 repos, 3266 commits). Brackets are Wilson 95% intervals:

| Setting | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pooled x2 floor 0h | 3266 | 182 | 471 | 2.59 | 260 | 133 | 24 | 52 | 2 | 55% (260/469) [51-60%] | 84% (393/469) [80-87%] | 11% (52/469) [9-14%] | 0 | 6.8 |
| Pooled x2 floor 6h | 3266 | 182 | 399 | 2.19 | 197 | 124 | 25 | 51 | 2 | 50% (197/397) [45-55%] | 81% (321/397) [77-84%] | 13% (51/397) [10-16%] | 0 | 9.0 |
| Pooled x2 floor 12h | 3266 | 182 | 359 | 1.97 | 163 | 119 | 24 | 51 | 2 | 46% (163/357) [41-51%] | 79% (282/357) [74-83%] | 14% (51/357) [11-18%] | 0 | 12.0 |
| Pooled x2 floor 24h | 3266 | 182 | 249 | 1.37 | 77 | 99 | 20 | 51 | 2 | 31% (77/247) [26-37%] | 71% (176/247) [65-77%] | 21% (51/247) [16-26%] | 0 | 24.0 |
| Pooled x2 floor 48h | 3266 | 182 | 175 | 0.96 | 38 | 68 | 20 | 48 | 1 | 22% (38/174) [16-29%] | 61% (106/174) [54-68%] | 28% (48/174) [21-35%] | 0 | 48.0 |

In-sample (the 11 repos from the sweep above), same intervals added:

| Setting | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pooled x2 floor 0h | 396 | 18 | 61 | 3.39 | 44 | 0 | 1 | 12 | 4 | 77% (44/57) [65-86%] | 77% (44/57) [65-86%] | 21% (12/57) [12-33%] | 0 | 0.6 |
| Pooled x2 floor 6h | 396 | 18 | 29 | 1.61 | 12 | 0 | 1 | 12 | 4 | 48% (12/25) [30-67%] | 48% (12/25) [30-67%] | 48% (12/25) [30-67%] | 0 | 6.0 |
| Pooled x2 floor 12h | 396 | 18 | 25 | 1.39 | 9 | 0 | 1 | 12 | 3 | 41% (9/22) [23-61%] | 41% (9/22) [23-61%] | 55% (12/22) [35-73%] | 0 | 12.0 |
| Pooled x2 floor 24h | 396 | 18 | 16 | 0.89 | 0 | 0 | 2 | 11 | 3 | 0% (0/13) [0-23%] | 0% (0/13) [0-23%] | 85% (11/13) [58-96%] | 0 | 24.0 |
| Pooled x2 floor 48h | 396 | 18 | 16 | 0.89 | 0 | 0 | 2 | 11 | 3 | 0% (0/13) [0-23%] | 0% (0/13) [0-23%] | 85% (11/13) [58-96%] | 0 | 48.0 |

**Results (pooled x2 rows):**
- **H1 (no missed stalls at 12h): PASS.** `missed` = 0 at 12h (and at every floor).
- **H2 (12h precision above 0h): PASS.** 12h real-stall precision 51/357 = 14% [11-18%] vs 52/469
  = 11% [9-14%] at 0h (exact: 51*469 = 23919 > 52*357 = 18564). The intervals overlap, so this is
  a point-estimate win that the sample cannot separate from noise.
- **H3 (PR #9's rule picks 12h again): FAIL.** The rule keeps floors with `missed == 0` and
  `real_stall` not below the floor-0 count (52). Floors 6h, 12h and 24h have 51 and 48h has 48, so
  all four lose at least one real stall and only floor 0 qualifies. The rule picks 0h (52/469 = 11%
  [9-14%]), not 12h. The default is not changed here.

**Honest reading:** the 12h floor did what it was meant to do on unseen repos: alerts per active
week fall from 2.59 to 1.97 and precision rises slightly, without a missed stall. But the gain is
small (11% to 14%, overlapping intervals; in-sample it was 21% to 55%) and it costs one real stall
(52 to 51) that the written rule treats as disqualifying. Precision in the held-out set is low
everywhere (11-28%) because most alerts are followed by a return within 14 days. The in-sample 55%
[35-73%] at 12h was optimistic.

Caveats: small n (12 repos, 51 to 52 real stalls); public solo repos are not Dave's habits; commits
only (the daemon's file watcher also resets the clock, so production alerts less); as-of
censoring (2 alerts at most are still inside the 14-day window and left out of the shares); the
chosen-floor default (`stall_min_hours = 12`) is unchanged by this check.
