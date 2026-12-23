# Wave wave2a Results

Completed at 2026-11-16 01:04:50. Mode: carlier_6w, 600.0s/inst, 1x6 cores, seed 303.

| Cell | PR #868 | Old Makespan | New Makespan | Old Bound | New Bound | Status | Valid | Time (s) | Events |
|---|---|---|---|---|---|---|---|---|---|
| hurinksdata25 | 861 | 861 | **860** | 837 | **837** | **BEATS_PR868** | True | 505.1s | TightGlobal-Carlier callback improved makespan to 860 at 504.4s |
| hurinksdata62 | 939 | 939 | **939** | 861 | **939** | **CLOSED** | True | 352.8s | TightGlobal-Carlier pushed bound to 939 at 352.1s |
| chambersbarnes6 | 863 | 863 | **863** | 775 | **863** | **CLOSED** | True | 141.7s | TightGlobal-Carlier pushed bound to 863 at 141.1s |

## BREAKTHROUGHS ACHIEVED
- **BEATS_PR868**: `hurinksdata25` (Hurinksdata25.fjs) -> Makespan: 860 (PR868: 861, diff: -1), Bound: 837, Valid: True, Time: 505.1s, Algo: Hybrid(carlier_6w)
- **CLOSED_OPTIMAL**: `hurinksdata62` (Hurinksdata62.fjs) -> Makespan: 939 (PR868: 939, diff: 0), Bound: 939, Valid: True, Time: 352.8s, Algo: Hybrid(carlier_6w)
- **CLOSED_OPTIMAL**: `chambersbarnes6` (ChambersBarnes6.fjs) -> Makespan: 863 (PR868: 863, diff: 0), Bound: 863, Valid: True, Time: 141.7s, Algo: Hybrid(carlier_6w)
