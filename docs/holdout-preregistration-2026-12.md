# Held-out check of the 12h stall floor: pre-registration (2026-12-06)

Written and committed **before** any held-out scoring. PR #9 chose `stall_min_hours = 12` on the
same 11 repos it was measured on (in-sample). This checks it on repos Spark has never seen.

## Held-out sample (frozen)
12 public, solo-builder GitHub repos chosen by a fixed rule, listed with HEAD SHAs in
[`holdout-repos-2026-12.json`](holdout-repos-2026-12.json):
- GitHub search, per language (Python, TypeScript): `created:2025-06-01..2025-12-31 stars:5..50
  fork:false archived:false`, sorted by stars, user-owned only, not in the training set.
- Keep a repo when, on its default branch: 40 to 1,500 commits; the top author has at least 90% of
  non-bot commits; first-to-last commit span is at least 56 days. First 6 kept per language.
- Selection ran 2026-12-06 (PT). 55 candidates were rejected by the rule (reasons in the JSON).
- The only look at the data before this file: one smoke run on a single repo to confirm that
  `spark backtest` reads `--no-checkout` clones. No pooled numbers were computed.

## Fixed analysis
`spark backtest <12 repos> --multiplier 2 --min-hours 0 6 12 24 48 --as-of 2026-12-06`, default
branch, the same labels as PR #8 (14-day real-stall window; alerts still inside it are censored).

## Hypotheses (judged on the pooled x2 rows)
- **H1 (no missed stalls):** at floor 12h, `missed == 0`.
- **H2 (floor helps):** real-stall precision at floor 12h is higher than at floor 0h.
- **H3 (rule transfers):** applying PR #9's written selection rule to the held-out rows picks 12h
  again. If it picks another floor, report it; the default is **not** changed in this PR.
- Every precision is reported as k/n with a Wilson 95% interval, because n is small.

Whatever the result, it goes into DEMO.md as measured, including a failed hypothesis.
