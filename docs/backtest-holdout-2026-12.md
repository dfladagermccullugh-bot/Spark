# Stall-alarm backtest

- As-of date: 2026-12-06 (UTC midnight)
- Branches: default checkout only
- Reproduce: `spark backtest /workspace/spark-holdout-repos/Aaaaamadeus__ComiTrans /workspace/spark-holdout-repos/Anmol-Baranwal__form-builder /workspace/spark-holdout-repos/Jiachen-T-Wang__GhostSuite /workspace/spark-holdout-repos/ankushthakur2007__miyami_websearch_tool /workspace/spark-holdout-repos/ceilf6__DayMate /workspace/spark-holdout-repos/ishandutta0098__atlas /workspace/spark-holdout-repos/jcfischer__supertag-cli /workspace/spark-holdout-repos/kakawaa__test_flow /workspace/spark-holdout-repos/lucidrains__simplicial-attention /workspace/spark-holdout-repos/mihailthebuilder__librethinker-extension /workspace/spark-holdout-repos/mralexsaavedra__spotiarr /workspace/spark-holdout-repos/npstorey__civic-ai-tools --multiplier 2 --min-hours 0 6 12 24 48 --ci --as-of 2026-12-06`
- Minimum threshold floors (h): 0, 6, 12, 24, 48

Shares use resolved (non-censored) alerts as the denominator, shown as k/n.

Brackets: Wilson 95% score interval (z = 1.96) for each k/n share.

## Pooled

| Setting | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pooled x2 floor 0h | 3266 | 182 | 471 | 2.59 | 260 | 133 | 24 | 52 | 2 | 55% (260/469) [51-60%] | 84% (393/469) [80-87%] | 11% (52/469) [9-14%] | 0 | 6.8 |
| Pooled x2 floor 6h | 3266 | 182 | 399 | 2.19 | 197 | 124 | 25 | 51 | 2 | 50% (197/397) [45-55%] | 81% (321/397) [77-84%] | 13% (51/397) [10-16%] | 0 | 9.0 |
| Pooled x2 floor 12h | 3266 | 182 | 359 | 1.97 | 163 | 119 | 24 | 51 | 2 | 46% (163/357) [41-51%] | 79% (282/357) [74-83%] | 14% (51/357) [11-18%] | 0 | 12.0 |
| Pooled x2 floor 24h | 3266 | 182 | 249 | 1.37 | 77 | 99 | 20 | 51 | 2 | 31% (77/247) [26-37%] | 71% (176/247) [65-77%] | 21% (51/247) [16-26%] | 0 | 24.0 |
| Pooled x2 floor 48h | 3266 | 182 | 175 | 0.96 | 38 | 68 | 20 | 48 | 1 | 22% (38/174) [16-29%] | 61% (106/174) [54-68%] | 28% (48/174) [21-35%] | 0 | 48.0 |

## Per repo, x2 floor 0h

| Repo | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aaaaamadeus__ComiTrans | 242 | 20 | 45 | 2.25 | 21 | 12 | 5 | 6 | 1 | 48% (21/44) [34-62%] | 75% (33/44) [61-85%] | 14% (6/44) [6-27%] | 0 | 11.2 |
| Anmol-Baranwal__form-builder | 69 | 9 | 22 | 2.44 | 10 | 4 | 1 | 7 | 0 | 45% (10/22) [27-65%] | 64% (14/22) [43-80%] | 32% (7/22) [16-53%] | 0 | 3.0 |
| Jiachen-T-Wang__GhostSuite | 320 | 8 | 41 | 5.12 | 32 | 6 | 0 | 3 | 0 | 78% (32/41) [63-88%] | 93% (38/41) [81-97%] | 7% (3/41) [3-19%] | 0 | 4.6 |
| ankushthakur2007__miyami_websearch_tool | 70 | 14 | 24 | 1.71 | 8 | 8 | 1 | 7 | 0 | 33% (8/24) [18-53%] | 67% (16/24) [47-82%] | 29% (7/24) [15-49%] | 0 | 7.8 |
| ceilf6__DayMate | 227 | 11 | 30 | 2.73 | 17 | 5 | 3 | 5 | 0 | 57% (17/30) [39-73%] | 73% (22/30) [56-86%] | 17% (5/30) [7-34%] | 0 | 3.2 |
| ishandutta0098__atlas | 64 | 4 | 9 | 2.25 | 4 | 2 | 1 | 2 | 0 | 44% (4/9) [19-73%] | 67% (6/9) [35-88%] | 22% (2/9) [6-55%] | 0 | 3.0 |
| jcfischer__supertag-cli | 426 | 18 | 71 | 3.94 | 47 | 17 | 2 | 5 | 0 | 66% (47/71) [55-76%] | 90% (64/71) [81-95%] | 7% (5/71) [3-15%] | 0 | 5.2 |
| kakawaa__test_flow | 96 | 15 | 17 | 1.13 | 4 | 9 | 2 | 2 | 0 | 24% (4/17) [10-47%] | 76% (13/17) [53-90%] | 12% (2/17) [3-34%] | 0 | 37.8 |
| lucidrains__simplicial-attention | 55 | 4 | 11 | 2.75 | 7 | 2 | 0 | 2 | 0 | 64% (7/11) [35-85%] | 82% (9/11) [52-95%] | 18% (2/11) [5-48%] | 0 | 10.0 |
| mihailthebuilder__librethinker-extension | 106 | 18 | 31 | 1.72 | 11 | 14 | 1 | 5 | 0 | 35% (11/31) [21-53%] | 81% (25/31) [64-91%] | 16% (5/31) [7-33%] | 0 | 17.4 |
| mralexsaavedra__spotiarr | 997 | 20 | 82 | 4.10 | 57 | 17 | 5 | 3 | 0 | 70% (57/82) [59-78%] | 90% (74/82) [82-95%] | 4% (3/82) [1-10%] | 0 | 1.4 |
| npstorey__civic-ai-tools | 594 | 41 | 88 | 2.15 | 42 | 37 | 3 | 5 | 1 | 48% (42/87) [38-59%] | 91% (79/87) [83-95%] | 6% (5/87) [2-13%] | 0 | 15.7 |

## Per repo, x2 floor 6h

| Repo | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aaaaamadeus__ComiTrans | 242 | 20 | 45 | 2.25 | 21 | 12 | 5 | 6 | 1 | 48% (21/44) [34-62%] | 75% (33/44) [61-85%] | 14% (6/44) [6-27%] | 0 | 11.2 |
| Anmol-Baranwal__form-builder | 69 | 9 | 15 | 1.67 | 3 | 4 | 2 | 6 | 0 | 20% (3/15) [7-45%] | 47% (7/15) [25-70%] | 40% (6/15) [20-64%] | 0 | 7.8 |
| Jiachen-T-Wang__GhostSuite | 320 | 8 | 35 | 4.38 | 27 | 5 | 0 | 3 | 0 | 77% (27/35) [61-88%] | 91% (32/35) [78-97%] | 9% (3/35) [3-22%] | 0 | 6.0 |
| ankushthakur2007__miyami_websearch_tool | 70 | 14 | 17 | 1.21 | 2 | 7 | 1 | 7 | 0 | 12% (2/17) [3-34%] | 53% (9/17) [31-74%] | 41% (7/17) [22-64%] | 0 | 17.6 |
| ceilf6__DayMate | 227 | 11 | 25 | 2.27 | 14 | 3 | 3 | 5 | 0 | 56% (14/25) [37-73%] | 68% (17/25) [48-83%] | 20% (5/25) [9-39%] | 0 | 6.0 |
| ishandutta0098__atlas | 64 | 4 | 7 | 1.75 | 2 | 2 | 1 | 2 | 0 | 29% (2/7) [8-64%] | 57% (4/7) [25-84%] | 29% (2/7) [8-64%] | 0 | 7.8 |
| jcfischer__supertag-cli | 426 | 18 | 61 | 3.39 | 38 | 16 | 2 | 5 | 0 | 62% (38/61) [50-73%] | 89% (54/61) [78-94%] | 8% (5/61) [4-18%] | 0 | 6.2 |
| kakawaa__test_flow | 96 | 15 | 16 | 1.07 | 3 | 9 | 2 | 2 | 0 | 19% (3/16) [7-43%] | 75% (12/16) [51-90%] | 12% (2/16) [3-36%] | 0 | 38.7 |
| lucidrains__simplicial-attention | 55 | 4 | 11 | 2.75 | 7 | 2 | 0 | 2 | 0 | 64% (7/11) [35-85%] | 82% (9/11) [52-95%] | 18% (2/11) [5-48%] | 0 | 10.0 |
| mihailthebuilder__librethinker-extension | 106 | 18 | 26 | 1.44 | 7 | 13 | 1 | 5 | 0 | 27% (7/26) [14-46%] | 77% (20/26) [58-89%] | 19% (5/26) [9-38%] | 0 | 18.8 |
| mralexsaavedra__spotiarr | 997 | 20 | 53 | 2.65 | 31 | 14 | 5 | 3 | 0 | 58% (31/53) [45-71%] | 85% (45/53) [73-92%] | 6% (3/53) [2-15%] | 0 | 6.0 |
| npstorey__civic-ai-tools | 594 | 41 | 88 | 2.15 | 42 | 37 | 3 | 5 | 1 | 48% (42/87) [38-59%] | 91% (79/87) [83-95%] | 6% (5/87) [2-13%] | 0 | 15.7 |

## Per repo, x2 floor 12h

| Repo | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aaaaamadeus__ComiTrans | 242 | 20 | 44 | 2.20 | 20 | 12 | 5 | 6 | 1 | 47% (20/43) [33-61%] | 74% (32/43) [60-85%] | 14% (6/43) [7-27%] | 0 | 12.0 |
| Anmol-Baranwal__form-builder | 69 | 9 | 14 | 1.56 | 2 | 4 | 2 | 6 | 0 | 14% (2/14) [4-40%] | 43% (6/14) [21-67%] | 43% (6/14) [21-67%] | 0 | 12.3 |
| Jiachen-T-Wang__GhostSuite | 320 | 8 | 31 | 3.88 | 23 | 5 | 0 | 3 | 0 | 74% (23/31) [57-86%] | 90% (28/31) [75-97%] | 10% (3/31) [3-25%] | 0 | 12.0 |
| ankushthakur2007__miyami_websearch_tool | 70 | 14 | 17 | 1.21 | 3 | 6 | 1 | 7 | 0 | 18% (3/17) [6-41%] | 53% (9/17) [31-74%] | 41% (7/17) [22-64%] | 0 | 17.6 |
| ceilf6__DayMate | 227 | 11 | 19 | 1.73 | 8 | 4 | 2 | 5 | 0 | 42% (8/19) [23-64%] | 63% (12/19) [41-81%] | 26% (5/19) [12-49%] | 0 | 12.0 |
| ishandutta0098__atlas | 64 | 4 | 6 | 1.50 | 1 | 2 | 1 | 2 | 0 | 17% (1/6) [3-56%] | 50% (3/6) [19-81%] | 33% (2/6) [10-70%] | 0 | 12.0 |
| jcfischer__supertag-cli | 426 | 18 | 47 | 2.61 | 27 | 13 | 2 | 5 | 0 | 57% (27/47) [43-70%] | 85% (40/47) [72-93%] | 11% (5/47) [5-23%] | 0 | 12.0 |
| kakawaa__test_flow | 96 | 15 | 16 | 1.07 | 3 | 9 | 2 | 2 | 0 | 19% (3/16) [7-43%] | 75% (12/16) [51-90%] | 12% (2/16) [3-36%] | 0 | 38.7 |
| lucidrains__simplicial-attention | 55 | 4 | 11 | 2.75 | 7 | 2 | 0 | 2 | 0 | 64% (7/11) [35-85%] | 82% (9/11) [52-95%] | 18% (2/11) [5-48%] | 0 | 12.0 |
| mihailthebuilder__librethinker-extension | 106 | 18 | 26 | 1.44 | 8 | 12 | 1 | 5 | 0 | 31% (8/26) [17-50%] | 77% (20/26) [58-89%] | 19% (5/26) [9-38%] | 0 | 18.8 |
| mralexsaavedra__spotiarr | 997 | 20 | 45 | 2.25 | 23 | 14 | 5 | 3 | 0 | 51% (23/45) [37-65%] | 82% (37/45) [69-91%] | 7% (3/45) [2-18%] | 0 | 12.0 |
| npstorey__civic-ai-tools | 594 | 41 | 83 | 2.02 | 38 | 36 | 3 | 5 | 1 | 46% (38/82) [36-57%] | 90% (74/82) [82-95%] | 6% (5/82) [3-13%] | 0 | 18.4 |

## Per repo, x2 floor 24h

| Repo | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aaaaamadeus__ComiTrans | 242 | 20 | 30 | 1.50 | 11 | 8 | 4 | 6 | 1 | 38% (11/29) [23-56%] | 66% (19/29) [47-80%] | 21% (6/29) [10-38%] | 0 | 24.0 |
| Anmol-Baranwal__form-builder | 69 | 9 | 12 | 1.33 | 1 | 3 | 2 | 6 | 0 | 8% (1/12) [1-35%] | 33% (4/12) [14-61%] | 50% (6/12) [25-75%] | 0 | 24.0 |
| Jiachen-T-Wang__GhostSuite | 320 | 8 | 10 | 1.25 | 4 | 3 | 0 | 3 | 0 | 40% (4/10) [17-69%] | 70% (7/10) [40-89%] | 30% (3/10) [11-60%] | 0 | 24.0 |
| ankushthakur2007__miyami_websearch_tool | 70 | 14 | 16 | 1.14 | 2 | 6 | 1 | 7 | 0 | 12% (2/16) [3-36%] | 50% (8/16) [28-72%] | 44% (7/16) [23-67%] | 0 | 24.0 |
| ceilf6__DayMate | 227 | 11 | 14 | 1.27 | 4 | 4 | 1 | 5 | 0 | 29% (4/14) [12-55%] | 57% (8/14) [33-79%] | 36% (5/14) [16-61%] | 0 | 24.0 |
| ishandutta0098__atlas | 64 | 4 | 5 | 1.25 | 0 | 3 | 0 | 2 | 0 | 0% (0/5) [0-43%] | 60% (3/5) [23-88%] | 40% (2/5) [12-77%] | 0 | 24.0 |
| jcfischer__supertag-cli | 426 | 18 | 27 | 1.50 | 12 | 8 | 2 | 5 | 0 | 44% (12/27) [28-63%] | 74% (20/27) [55-87%] | 19% (5/27) [8-37%] | 0 | 24.0 |
| kakawaa__test_flow | 96 | 15 | 14 | 0.93 | 1 | 9 | 2 | 2 | 0 | 7% (1/14) [1-31%] | 71% (10/14) [45-88%] | 14% (2/14) [4-40%] | 0 | 43.6 |
| lucidrains__simplicial-attention | 55 | 4 | 4 | 1.00 | 1 | 1 | 0 | 2 | 0 | 25% (1/4) [5-70%] | 50% (2/4) [15-85%] | 50% (2/4) [15-85%] | 0 | 24.0 |
| mihailthebuilder__librethinker-extension | 106 | 18 | 24 | 1.33 | 8 | 10 | 1 | 5 | 0 | 33% (8/24) [18-53%] | 75% (18/24) [55-88%] | 21% (5/24) [9-40%] | 0 | 24.0 |
| mralexsaavedra__spotiarr | 997 | 20 | 26 | 1.30 | 8 | 10 | 5 | 3 | 0 | 31% (8/26) [17-50%] | 69% (18/26) [50-83%] | 12% (3/26) [4-29%] | 0 | 24.0 |
| npstorey__civic-ai-tools | 594 | 41 | 67 | 1.63 | 25 | 34 | 2 | 5 | 1 | 38% (25/66) [27-50%] | 89% (59/66) [80-95%] | 8% (5/66) [3-17%] | 0 | 24.0 |

## Per repo, x2 floor 48h

| Repo | Commits | Active wks | Alerts | Alerts/active wk | resumed_24h | resumed_7d | resumed_14d | real_stall | censored | Resumed within 24h | Resumed within 7d | Real-stall precision | Missed | Median h to alert |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aaaaamadeus__ComiTrans | 242 | 20 | 19 | 0.95 | 1 | 7 | 4 | 6 | 1 | 6% (1/18) [1-26%] | 44% (8/18) [25-66%] | 33% (6/18) [16-56%] | 0 | 48.0 |
| Anmol-Baranwal__form-builder | 69 | 9 | 11 | 1.22 | 2 | 1 | 3 | 5 | 0 | 18% (2/11) [5-48%] | 27% (3/11) [10-57%] | 45% (5/11) [21-72%] | 0 | 48.0 |
| Jiachen-T-Wang__GhostSuite | 320 | 8 | 7 | 0.88 | 3 | 1 | 0 | 3 | 0 | 43% (3/7) [16-75%] | 57% (4/7) [25-84%] | 43% (3/7) [16-75%] | 0 | 48.0 |
| ankushthakur2007__miyami_websearch_tool | 70 | 14 | 14 | 1.00 | 2 | 5 | 1 | 6 | 0 | 14% (2/14) [4-40%] | 50% (7/14) [27-73%] | 43% (6/14) [21-67%] | 0 | 48.0 |
| ceilf6__DayMate | 227 | 11 | 10 | 0.91 | 0 | 4 | 1 | 5 | 0 | 0% (0/10) [0-28%] | 40% (4/10) [17-69%] | 50% (5/10) [24-76%] | 0 | 48.0 |
| ishandutta0098__atlas | 64 | 4 | 5 | 1.25 | 1 | 2 | 0 | 2 | 0 | 20% (1/5) [4-62%] | 60% (3/5) [23-88%] | 40% (2/5) [12-77%] | 0 | 48.0 |
| jcfischer__supertag-cli | 426 | 18 | 15 | 0.83 | 2 | 7 | 2 | 4 | 0 | 13% (2/15) [4-38%] | 60% (9/15) [36-80%] | 27% (4/15) [11-52%] | 0 | 48.0 |
| kakawaa__test_flow | 96 | 15 | 14 | 0.93 | 2 | 8 | 2 | 2 | 0 | 14% (2/14) [4-40%] | 71% (10/14) [45-88%] | 14% (2/14) [4-40%] | 0 | 48.0 |
| lucidrains__simplicial-attention | 55 | 4 | 3 | 0.75 | 1 | 0 | 0 | 2 | 0 | 33% (1/3) [6-79%] | 33% (1/3) [6-79%] | 67% (2/3) [21-94%] | 0 | 48.0 |
| mihailthebuilder__librethinker-extension | 106 | 18 | 17 | 0.94 | 4 | 7 | 1 | 5 | 0 | 24% (4/17) [10-47%] | 65% (11/17) [41-83%] | 29% (5/17) [13-53%] | 0 | 48.0 |
| mralexsaavedra__spotiarr | 997 | 20 | 18 | 0.90 | 6 | 5 | 4 | 3 | 0 | 33% (6/18) [16-56%] | 61% (11/18) [39-80%] | 17% (3/18) [6-39%] | 0 | 48.0 |
| npstorey__civic-ai-tools | 594 | 41 | 42 | 1.02 | 14 | 21 | 2 | 5 | 0 | 33% (14/42) [21-48%] | 83% (35/42) [69-92%] | 12% (5/42) [5-25%] | 0 | 48.0 |

