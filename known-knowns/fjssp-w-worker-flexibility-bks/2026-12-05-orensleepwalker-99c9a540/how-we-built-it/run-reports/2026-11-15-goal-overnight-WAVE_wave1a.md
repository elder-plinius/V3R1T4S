# Wave wave1a Results

Completed at 2026-11-16 00:22:15. Mode: hybrid, 450.0s/inst, 2x3 cores, seed 202.

| Cell | PR #868 | Old Makespan | New Makespan | Old Bound | New Bound | Status | Valid | Time (s) | Events |
|---|---|---|---|---|---|---|---|---|---|
| hurinksdata57 | 1000 | 1003 | **995** | 869 | **878** | **BEATS_PR868** | True | 367.8s | TightGlobal-Carlier callback improved makespan to 995 at 366.8s |
| hurinksdata25 | 861 | 861 | **861** | 823 | **837** | **TIED** | True | 451.1s | TightGlobal-Carlier pushed bound to 837 at 450.1s |
| hurinksdata62 | 939 | 939 | **939** | 861 | **861** | **TIED** | True | 452.4s | - |
| chambersbarnes6 | 863 | 863 | **863** | 775 | **775** | **TIED** | True | 451.1s | - |

## BREAKTHROUGHS ACHIEVED
- **BEATS_PR868**: `hurinksdata57` (Hurinksdata57.fjs) -> Makespan: 995 (PR868: 1000, diff: -5), Bound: 878, Valid: True, Time: 367.8s, Algo: Hybrid(hybrid)
