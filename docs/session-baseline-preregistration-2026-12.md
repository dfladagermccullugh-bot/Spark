# Pre-registration: session-gap baseline for the stall alarm (Dec 13, 2026)

Written by Portfolio PM on Sunday, Dec 13, 2026, before any session-baseline number was computed.
Nothing below may be edited after scoring; errata go in a separate section at the end.

## Why
The backtest (DEMO.md, "Honest reading") showed the median alert threshold is only 0.6-2.4 h,
because commits come in bursts and `avg_gap` (mean gap between consecutive commits) is tiny.
Real-stall precision at the production setting (x2, 12 h floor) is 14% held-out (51/357) and the
12 h floor's own selection rule failed (H3, Dec 6). The baseline, not the multiplier, is the suspect.

## The rule under test (fixed, not tuned)
- Group commits into work sessions: a gap of more than **4 hours** starts a new session.
- `session_gap` = **median** of the gaps between sessions (gaps > 4 h) seen so far, computed as of
  each moment exactly like the current replay. With fewer than 3 between-session gaps, fall back
  to the current production baseline for that moment.
- Threshold = `max(session_gap * multiplier, min_hours)`, strict `>` as today.
- Compared settings: current production (`mean`, x2, floor 12 h) vs `session` (x2, floor 12 h).
  Also reported, not judged: `session` at x1 and x4.

## Data (both frozen)
- In-sample: the 11 repos in `/workspace/spark-backtest-repos/*`, as-of 2026-11-23.
- Held-out: the 12 repos in `docs/holdout-repos-2026-12.json` (`/workspace/spark-holdout-repos/*`),
  as-of 2026-12-06. These were used to test the floor, never to design this rule.
- Default checkout, labels and censoring exactly as `spark backtest` defines them today.

## Hypotheses (judged separately on each set; pooled rows)
- **H1 (no new misses):** `session` misses no more real stalls than `mean`.
- **H2 (precision):** `session` real-stall precision is higher than `mean` (point estimate).
- **H3 (fewer unneeded nudges):** `session` has fewer alerts per active week than `mean`.

## Decision rule
- The production default does **not** change in this PR whatever the result. The rule ships as an
  opt-in setting and a `spark backtest --baseline session` option.
- If H1, H2 and H3 pass on **both** sets, the PM recommends to Dave that `session` become the
  default (his call). If any fails, DEMO.md says so plainly and the default stays `mean`.
