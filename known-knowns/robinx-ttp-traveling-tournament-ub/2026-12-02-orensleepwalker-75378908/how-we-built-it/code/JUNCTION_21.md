# Junction-21 — Frozen Campaign Checkpoint (`2026-12-02 08:31`)

Promoted from [JUNCTION_19.md](file://WORKSPACE/scans/2026-11-28-ttp-charlie/JUNCTION_19.md) after banking **WR #20 (`INCR32 142,364`, `-228` pts)** and **WR #21 (`LINE32 8,928`, `-4` pts)** — completing a **100% CLEAN SWEEP (`11 / 11`) of every `n ≡ 2 (mod 6)` Tier 1A gap-spike row (`n = 20, 26, 32, 38`)**!

**Grand Total:** **21 Dual-Verified Classic TTP World Records** (`13/16` Tier 1A, `5/7` Tier 1B, `3/8` Tier 2; `100%` fresh starts, verified by both `ttp_check.py` and `RobinX Validator 2.0`).

---

## Open Branches Standing at **`Junction-21`**

1. **Branch 1 (`~1.5–2h`, NEW Analytical Construction) — `n = 6m` Super-Cluster `P_3` (`staggered_p3_6m.py`):**
   - **Why:** All 3 remaining un-won Tier 1A rows (`LINE18`, `CIRC24`, `LINE24`) plus `CIRC30/36`, `LINE30/36`, `INCR24/30/36`, `GAL24`, `BRA24` are **`n = 6m`** (`Q = n/3` even, zero apex team!), where `sh=3` polygon sweeps hit a `+3.8%–10.5%` wall. Deriving the `n = 6m` `3`-team cluster `P_3` construction unlocks this entire family.
2. **Branch 2 (`~1h`, NEW Structural Upgrade on `P_3`) — Exact Min-Cost `3`-Partition Constellation `P_3` on `GAL28` (`+0.86%`) & `NFL28` (`+1.93%`):**
   - **Why:** Instead of slicing a 1D TSP ring into triples, solve the exact MILP/CP-SAT **minimum-diameter `3`-city partition** of `n - 1 = 27` cities into `9` optimal constellations (`< 2s`), then plug directly into `Staggered P_3` + `ttsa_v4` (`GAL28` is only `+642` pts / `+0.86%` away!).
3. **Branch 3 (`~1.5–2h`, Lower Odds) — General-Metric `2D/3D` Beam Search (`beam_metric.cpp`) on `BRA24`, `GAL22`, `GAL24`:**
   - Lowest odds due to the `n >= 22` constructive beam depth wall observed in `B1-v2.2` and `beam_circ`.
