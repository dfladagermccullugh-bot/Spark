# Stall-alarm backtest

- As-of date: 2026-11-23 (UTC midnight)
- Branches: default checkout only
- Reproduce: `spark backtest /workspace/spark-backtest-repos/Kaban-Plus-Ultra /workspace/spark-backtest-repos/MCP-Bridge-Dashboard /workspace/spark-backtest-repos/Moth /workspace/spark-backtest-repos/NutriCostOptimzer /workspace/spark-backtest-repos/Open-Island-Transit-Data /workspace/spark-backtest-repos/Spark /workspace/spark-backtest-repos/ThoughStream /workspace/spark-backtest-repos/Verity /workspace/spark-backtest-repos/everyday_watcher /workspace/spark-backtest-repos/reel-to-md /workspace/spark-backtest-repos/tarot_deck --multiplier 2 --min-hours 0 6 12 24 48 --ci --as-of 2026-11-23`
- Minimum threshold floors (h): 0, 6, 12, 24, 48

Shares use resolved (non-censored) alerts as the denominator, shown as k/n.

Brackets: Wilson 95% score interval (z = 1.96) for each k/n share.

## Pooled

| Setting | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pooled x2 floor 0h | 396 | 18 | 61 | 3.39 | 44 | 0 | 1 | 12 | 4 | 77% (44/57) [65-86%] | 77% (44/57) [65-86%] | 21% (12/57) [12-33%] | 0 | 0.6 |
| Pooled x2 floor 6h | 396 | 18 | 29 | 1.61 | 12 | 0 | 1 | 12 | 4 | 48% (12/25) [30-67%] | 48% (12/25) [30-67%] | 48% (12/25) [30-67%] | 0 | 6.0 |
| Pooled x2 floor 12h | 396 | 18 | 25 | 1.39 | 9 | 0 | 1 | 12 | 3 | 41% (9/22) [23-61%] | 41% (9/22) [23-61%] | 55% (12/22) [35-73%] | 0 | 12.0 |
| Pooled x2 floor 24h | 396 | 18 | 16 | 0.89 | 0 | 0 | 2 | 11 | 3 | 0% (0/13) [0-23%] | 0% (0/13) [0-23%] | 85% (11/13) [58-96%] | 0 | 24.0 |
| Pooled x2 floor 48h | 396 | 18 | 16 | 0.89 | 0 | 0 | 2 | 11 | 3 | 0% (0/13) [0-23%] | 0% (0/13) [0-23%] | 85% (11/13) [58-96%] | 0 | 48.0 |

## Per repo, x2 floor 0h

| Repo | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kaban-Plus-Ultra | 78 | 1 | 11 | 11.00 | 10 | 0 | 0 | 1 | 0 | 91% (10/11) [62-98%] | 91% (10/11) [62-98%] | 9% (1/11) [2-38%] | 0 | 2.0 |
| MCP-Bridge-Dashboard | 8 | 1 | 2 | 2.00 | 1 | 0 | 0 | 1 | 0 | 50% (1/2) [9-91%] | 50% (1/2) [9-91%] | 50% (1/2) [9-91%] | 0 | 0.5 |
| Moth | 23 | 1 | 4 | 4.00 | 3 | 0 | 0 | 1 | 0 | 75% (3/4) [30-95%] | 75% (3/4) [30-95%] | 25% (1/4) [5-70%] | 0 | 0.2 |
| NutriCostOptimzer | 23 | 2 | 5 | 2.50 | 3 | 0 | 0 | 2 | 0 | 60% (3/5) [23-88%] | 60% (3/5) [23-88%] | 40% (2/5) [12-77%] | 0 | 0.4 |
| Open-Island-Transit-Data | 95 | 1 | 6 | 6.00 | 5 | 0 | 0 | 0 | 1 | 100% (5/5) [57-100%] | 100% (5/5) [57-100%] | 0% (0/5) [0-43%] | 0 | 1.8 |
| Spark | 16 | 2 | 3 | 1.50 | 1 | 0 | 0 | 1 | 1 | 50% (1/2) [9-91%] | 50% (1/2) [9-91%] | 50% (1/2) [9-91%] | 0 | 0.4 |
| ThoughStream | 3 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 0.6 |
| Verity | 140 | 6 | 23 | 3.83 | 18 | 0 | 1 | 3 | 1 | 82% (18/22) [61-93%] | 82% (18/22) [61-93%] | 14% (3/22) [5-33%] | 0 | 0.2 |
| everyday_watcher | 4 | 1 | 3 | 3.00 | 2 | 0 | 0 | 1 | 0 | 67% (2/3) [21-94%] | 67% (2/3) [21-94%] | 33% (1/3) [6-79%] | 0 | 0.0 |
| reel-to-md | 2 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 14.8 |
| tarot_deck | 4 | 1 | 2 | 2.00 | 1 | 0 | 0 | 0 | 1 | 100% (1/1) [21-100%] | 100% (1/1) [21-100%] | 0% (0/1) [0-79%] | 0 | 1.6 |

## Per repo, x2 floor 6h

| Repo | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kaban-Plus-Ultra | 78 | 1 | 6 | 6.00 | 5 | 0 | 0 | 1 | 0 | 83% (5/6) [44-97%] | 83% (5/6) [44-97%] | 17% (1/6) [3-56%] | 0 | 6.0 |
| MCP-Bridge-Dashboard | 8 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 6.0 |
| Moth | 23 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 6.0 |
| NutriCostOptimzer | 23 | 2 | 2 | 1.00 | 0 | 0 | 0 | 2 | 0 | 0% (0/2) [0-66%] | 0% (0/2) [0-66%] | 100% (2/2) [34-100%] | 0 | 6.0 |
| Open-Island-Transit-Data | 95 | 1 | 5 | 5.00 | 4 | 0 | 0 | 0 | 1 | 100% (4/4) [51-100%] | 100% (4/4) [51-100%] | 0% (0/4) [0-49%] | 0 | 6.0 |
| Spark | 16 | 2 | 2 | 1.00 | 0 | 0 | 0 | 1 | 1 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 27.0 |
| ThoughStream | 3 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 6.0 |
| Verity | 140 | 6 | 8 | 1.33 | 3 | 0 | 1 | 3 | 1 | 43% (3/7) [16-75%] | 43% (3/7) [16-75%] | 43% (3/7) [16-75%] | 0 | 6.0 |
| everyday_watcher | 4 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 6.0 |
| reel-to-md | 2 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 14.8 |
| tarot_deck | 4 | 1 | 1 | 1.00 | 0 | 0 | 0 | 0 | 1 | n/a | n/a | n/a | 0 | 6.0 |

## Per repo, x2 floor 12h

| Repo | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kaban-Plus-Ultra | 78 | 1 | 5 | 5.00 | 4 | 0 | 0 | 1 | 0 | 80% (4/5) [38-96%] | 80% (4/5) [38-96%] | 20% (1/5) [4-62%] | 0 | 12.0 |
| MCP-Bridge-Dashboard | 8 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 12.0 |
| Moth | 23 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 12.0 |
| NutriCostOptimzer | 23 | 2 | 2 | 1.00 | 0 | 0 | 0 | 2 | 0 | 0% (0/2) [0-66%] | 0% (0/2) [0-66%] | 100% (2/2) [34-100%] | 0 | 12.0 |
| Open-Island-Transit-Data | 95 | 1 | 2 | 2.00 | 2 | 0 | 0 | 0 | 0 | 100% (2/2) [34-100%] | 100% (2/2) [34-100%] | 0% (0/2) [0-66%] | 0 | 12.0 |
| Spark | 16 | 2 | 2 | 1.00 | 0 | 0 | 0 | 1 | 1 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 30.0 |
| ThoughStream | 3 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 12.0 |
| Verity | 140 | 6 | 8 | 1.33 | 3 | 0 | 1 | 3 | 1 | 43% (3/7) [16-75%] | 43% (3/7) [16-75%] | 43% (3/7) [16-75%] | 0 | 12.0 |
| everyday_watcher | 4 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 12.0 |
| reel-to-md | 2 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 14.8 |
| tarot_deck | 4 | 1 | 1 | 1.00 | 0 | 0 | 0 | 0 | 1 | n/a | n/a | n/a | 0 | 12.0 |

## Per repo, x2 floor 24h

| Repo | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kaban-Plus-Ultra | 78 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 24.0 |
| MCP-Bridge-Dashboard | 8 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 24.0 |
| Moth | 23 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 24.0 |
| NutriCostOptimzer | 23 | 2 | 2 | 1.00 | 0 | 0 | 0 | 2 | 0 | 0% (0/2) [0-66%] | 0% (0/2) [0-66%] | 100% (2/2) [34-100%] | 0 | 24.0 |
| Open-Island-Transit-Data | 95 | 1 | 0 | 0.00 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a | 0 | n/a |
| Spark | 16 | 2 | 2 | 1.00 | 0 | 0 | 0 | 1 | 1 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 36.0 |
| ThoughStream | 3 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 24.0 |
| Verity | 140 | 6 | 5 | 0.83 | 0 | 0 | 2 | 2 | 1 | 0% (0/4) [0-49%] | 0% (0/4) [0-49%] | 50% (2/4) [15-85%] | 0 | 24.0 |
| everyday_watcher | 4 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 24.0 |
| reel-to-md | 2 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 24.0 |
| tarot_deck | 4 | 1 | 1 | 1.00 | 0 | 0 | 0 | 0 | 1 | n/a | n/a | n/a | 0 | 24.0 |

## Per repo, x2 floor 48h

| Repo | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Kaban-Plus-Ultra | 78 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 48.0 |
| MCP-Bridge-Dashboard | 8 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 48.0 |
| Moth | 23 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 48.0 |
| NutriCostOptimzer | 23 | 2 | 2 | 1.00 | 0 | 0 | 0 | 2 | 0 | 0% (0/2) [0-66%] | 0% (0/2) [0-66%] | 100% (2/2) [34-100%] | 0 | 48.0 |
| Open-Island-Transit-Data | 95 | 1 | 0 | 0.00 | 0 | 0 | 0 | 0 | 0 | n/a | n/a | n/a | 0 | n/a |
| Spark | 16 | 2 | 2 | 1.00 | 0 | 0 | 0 | 1 | 1 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 48.0 |
| ThoughStream | 3 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 48.0 |
| Verity | 140 | 6 | 5 | 0.83 | 0 | 0 | 2 | 2 | 1 | 0% (0/4) [0-49%] | 0% (0/4) [0-49%] | 50% (2/4) [15-85%] | 0 | 48.0 |
| everyday_watcher | 4 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 48.0 |
| reel-to-md | 2 | 1 | 1 | 1.00 | 0 | 0 | 0 | 1 | 0 | 0% (0/1) [0-79%] | 0% (0/1) [0-79%] | 100% (1/1) [21-100%] | 0 | 48.0 |
| tarot_deck | 4 | 1 | 1 | 1.00 | 0 | 0 | 0 | 0 | 1 | n/a | n/a | n/a | 0 | 48.0 |

