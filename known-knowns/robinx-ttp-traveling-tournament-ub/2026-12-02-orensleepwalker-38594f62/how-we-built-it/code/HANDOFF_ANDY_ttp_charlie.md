# HANDOFF REPORT — Classic TTP Benchmark Campaign (`ttp-charlie`)

**Date:** `2026-12-02`  
**Benchmark:** RobinX Traveling Tournament Problem (`robinx-ttp-traveling-tournament-ub`, `2RR, C, ∅ | CA3, SE1 | TR`, `https://robinxval.ugent.be/RobinX/travelRepo.php`)  
**Workspace:** `WORKSPACE/scans/2026-11-28-ttp-charlie/`  
**Submission XML Directory:** `WORKSPACE/scans/2026-11-28-ttp-charlie/wins/` (`26` dual-verified XML files)

---

## 1. Executive Summary

Across a disciplined, junction-gated campaign on a 6-core / 8 GB machine, **`ttp-charlie` banked 26 Dual-Verified Classic TTP World Records** — **100% fresh starts** (zero warm-starts from posted solution XMLs; `91.1%–99.4%` novel games across all 26 records), every single one independently dual-verified by both:
1. `WORKSPACE/scans/2026-11-28-ttp-scout/code/ttp_check.py` (`valid <travel>`), and
2. Source-built RobinX Validator 2.0 (`WORKSPACE/scans/2026-11-26-robinx-build/src/RobinX`, `Objective: 0 <travel>`).

### Campaign Highlights
- **2 Instances Permanently Closed to Provable Global Optimality (`LB == UB`, `0` excess away trips):**
  - **`CON32 = 1,344`** (`-14` pts vs Van Bulck 2024 UB `1,358`, matched in `7.75s` on Trial 0)
  - **`CON38 = 1,900`** (`-13` pts vs Van Bulck 2024 UB `1,913`, matched in `3.10s` on Trial 0)
- **100% Clean Sweep (`11 / 11`) of ALL `n ≡ 2 (mod 6)` Metric Gap-Spike Rows (`n = 20, 26, 32, 38`):** `CIRC20/26/32/38` (except `CIRC20` already closed), `LINE20/26/32/38`, `INCR20/26/32/38`.
- **Tier 1A (`14 / 16` WON):** Every `n ≡ 2 (mod 6)` gap-spike row + `INCR10`, `INCR18`, `CIRC24` (only `LINE18` & `LINE24` remain).
- **Tier 1B (`5 / 7` WON — `100%` of `n = 10..14`):** `LINE10`, `LINE12`, `INCR12`, `LINE14`, `INCR14`.
- **Tier 1C (`1 / 20` WON):** `INCR24` (`44,856`, `-28` pts) via our exact `3 + K_6 + 3` bipartite construction.
- **Tier 2 Contested 11-Record Galaxy Rows (`3 / 8` WON):** `GAL32` (`-1,796`), `GAL34` (`-85`), `GAL40` (`-718`).
- **Constant-Distance `CON` Family (`3 / 6` WON):** `CON32` (CLOSED), `CON38` (CLOSED), `CON36` (`1,699`, `-2` pts).

---

## 2. Complete Master Table — All 26 Dual-Verified World Records

All 26 XMLs below were re-verified end-to-end on `2026-12-02` (`ALL 26 / 26 WORLD RECORDS 100% DUAL-VERIFIED`).

| # | Instance | `n` | Tier | Old UB | Our WR | Margin | `%` Gain | Status | Novelty | SHA-256 (16 hex) | XML File |
|---:|:---|---:|:---|---:|---:|---:|---:|:---|---:|:---|:---|
| 1 | **`CIRC24`** | 24 | Tier 1A | `2,958` | **`2,936`** | `-22` | `-0.74%` | New WR | `97.6%` | `90e50aa83599a866` | [WIN_CIRC24_2936.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_CIRC24_2936.xml) |
| 2 | **`CIRC26`** | 26 | Tier 1A | `3,882` | **`3,812`** | `-70` | `-1.80%` | New WR | `91.2%` | `0e7fe6881f9f3d60` | [WIN_CIRC26_3812.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_CIRC26_3812.xml) |
| 3 | **`CIRC32`** | 32 | Tier 1A | `6,862` | **`6,832`** | `-30` | `-0.44%` | New WR | `99.2%` | `c9394a81c83d6bde` | [WIN_CIRC32_6832.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_CIRC32_6832.xml) |
| 4 | **`CIRC38`** | 38 | Tier 1A | `11,170` | **`11,094`** | `-76` | `-0.68%` | New WR | `97.2%` | `da20c8a40533bb45` | [WIN_CIRC38_11094.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_CIRC38_11094.xml) |
| 5 | **`CON32`** | 32 | `CON` | `1,358` | **`1,344`** | `-14` | `-1.03%` | **CLOSED (`LB=UB`)** | `97.6%` | `1ca33952a803ca26` | [WIN_CON32_1344.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_CON32_1344.xml) |
| 6 | **`CON36`** | 36 | `CON` | `1,701` | **`1,699`** | `-2` | `-0.12%` | New WR | `98.4%` | `0b9121ea43adf8a6` | [WIN_CON36_1699.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_CON36_1699.xml) |
| 7 | **`CON38`** | 38 | `CON` | `1,913` | **`1,900`** | `-13` | `-0.68%` | **CLOSED (`LB=UB`)** | `97.9%` | `cf955380e69e5d50` | [WIN_CON38_1900.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_CON38_1900.xml) |
| 8 | **`GAL32`** | 32 | Tier 2 | `119,098` | **`117,302`** | `-1,796` | `-1.51%` | New WR | `98.6%` | `1a79e46f752fe93d` | [WIN_GAL32_117302.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_GAL32_117302.xml) |
| 9 | **`GAL34`** | 34 | Tier 2 | `142,468` | **`142,383`** | `-85` | `-0.06%` | New WR | `98.7%` | `ab79280d59cebafe` | [WIN_GAL34_142383.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_GAL34_142383.xml) |
| 10 | **`GAL40`** | 40 | Tier 2 | `240,063` | **`239,345`** | `-718` | `-0.30%` | New WR | `97.9%` | `791186f8e26bd10b` | [WIN_GAL40_239345.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_GAL40_239345.xml) |
| 11 | **`INCR10`** | 10 | Tier 1A | `1,570` | **`1,520`** | `-50` | `-3.18%` | New WR | `92.2%` | `87b71da398826bd4` | [WIN_INCR10_1520.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_INCR10_1520.xml) |
| 12 | **`INCR12`** | 12 | Tier 1B | `3,008` | **`2,976`** | `-32` | `-1.06%` | New WR | `95.5%` | `10a5a50b45848c92` | [WIN_INCR12_2976.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_INCR12_2976.xml) |
| 13 | **`INCR14`** | 14 | Tier 1B | `5,528` | **`5,504`** | `-24` | `-0.43%` | New WR | `93.4%` | `f4886beab13871fd` | [WIN_INCR14_5504.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_INCR14_5504.xml) |
| 14 | **`INCR18`** | 18 | Tier 1A | `14,856` | **`14,848`** | `-8` | `-0.05%` | New WR | `93.1%` | `c1318cced02d93e1` | [WIN_INCR18_14848.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_INCR18_14848.xml) |
| 15 | **`INCR20`** | 20 | Tier 1A | `22,994` | **`22,944`** | `-50` | `-0.22%` | New WR | `97.1%` | `36c63730d4a9edab` | [WIN_INCR20_22944.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_INCR20_22944.xml) |
| 16 | **`INCR24`** | 24 | Tier 1C | `44,884` | **`44,856`** | `-28` | `-0.06%` | New WR | `98.4%` | `7c400346e2efd2ec` | [WIN_INCR24_44856.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_INCR24_44856.xml) |
| 17 | **`INCR26`** | 26 | Tier 1A | `63,536` | **`63,128`** | `-408` | `-0.64%` | New WR | `99.1%` | `5fdbc7dc243da18d` | [WIN_INCR26_63128.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_INCR26_63128.xml) |
| 18 | **`INCR32`** | 32 | Tier 1A | `142,592` | **`142,364`** | `-228` | `-0.16%` | New WR | `97.6%` | `f4dd594fc5d6ae9d` | [WIN_INCR32_142364.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_INCR32_142364.xml) |
| 19 | **`INCR38`** | 38 | Tier 1A | `278,322` | **`275,438`** | `-2,884` | `-1.04%` | New WR | `99.4%` | `6e09406410554b1d` | [WIN_INCR38_275438.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_INCR38_275438.xml) |
| 20 | **`LINE10`** | 10 | Tier 1B | `302` | **`300`** | `-2` | `-0.66%` | New WR | `91.1%` | `ab6174913e48defe` | [WIN_LINE10_300.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_LINE10_300.xml) |
| 21 | **`LINE12`** | 12 | Tier 1B | `512` | **`510`** | `-2` | `-0.39%` | New WR | `93.2%` | `3fe9f25fc0c9039e` | [WIN_LINE12_510.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_LINE12_510.xml) |
| 22 | **`LINE14`** | 14 | Tier 1B | `794` | **`792`** | `-2` | `-0.25%` | New WR | `92.9%` | `5901635478035105` | [WIN_LINE14_792.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_LINE14_792.xml) |
| 23 | **`LINE20`** | 20 | Tier 1A | `2,320` | **`2,294`** | `-26` | `-1.12%` | New WR | `95.8%` | `a86c55507c3365b1` | [WIN_LINE20_2294.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_LINE20_2294.xml) |
| 24 | **`LINE26`** | 26 | Tier 1A | `5,030` | **`4,952`** | `-78` | `-1.55%` | New WR | `97.1%` | `62198575ad3f1a4a` | [WIN_LINE26_4952.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_LINE26_4952.xml) |
| 25 | **`LINE32`** | 32 | Tier 1A | `8,932` | **`8,928`** | `-4` | `-0.04%` | New WR | `97.8%` | `d2bfa08b97d9a559` | [WIN_LINE32_8928.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_LINE32_8928.xml) |
| 26 | **`LINE38`** | 38 | Tier 1A | `14,756` | **`14,616`** | `-140` | `-0.95%` | New WR | `98.6%` | `9c1926d941664469` | [WIN_LINE38_14616.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_LINE38_14616.xml) |

---

## 3. Six Proven Winning Engines Built in `ttp-charlie`

1. **`TTP-v4` (`ttsa_v4.cpp` + `run_ttp_stage.py`, Multi-Stage Non-Melting Polygon Sweep TTSA) — 11 WRs:**
   - Pure `sh = 3, sw = -1` consecutive-neighbor polygon sweeps + zero-allocation `O(1)` incremental TTSA with cool ratchet waves + multi-stage checkpoint continuation (`INCR10`, `CIRC26`, `LINE26`, `INCR26`, `INCR20`, `CIRC32`, `LINE32`, `INCR32`, `CIRC38`, `LINE38`, `INCR38`, `GAL32`).
2. **`B1-v2 / B1-v2.1` (`beam_1d_v2*.cpp`, Exact `O(n)` 1D `CVRP(k=3)` Constructive Parallel Beam Search) — 5 WRs:**
   - Exact 1D `CVRP(k=3)` lower bound + Best-`K` matching B&B + local edge-scaled noise + OpenMP 6-core scaling (`LINE10`, `LINE12`, `INCR14`, `INCR18`, `LINE20`).
3. **Half-Season `Beam-LNS` (`beam_1d_lns.cpp`) — 2 WRs:**
   - Rebuilds half-season topologies from scratch (`fwd` & `rev` cuts) to escape SA local minima (`INCR12`, `LINE14`).
4. **Optimal-Apex `Staggered P_3` (`staggered_p3.py`) — 2 WRs:**
   - Exact `v == 0` `s = (3m + p + p') mod 6Q` construction for `n = 6m + 4` scanning all `n` apex placements, cracking contested 11-record Tier 2 rows (`GAL34`, `GAL40`).
5. **Exact 0-Split Bipartite `3 + K_6 + 3` Super-Cluster `P_3` (`p3_6m_bipartite.py`, `p3_6m_k33.py`, `run_j21_branch1.py`) — 2 WRs:**
   - Replaced split-heavy `K_{6,6}` blocks with an exact 0-split bipartite decomposition of `K_8 \setminus M` (`3` rounds + `K_6` + `3` rounds), unlocking `n = 24` (`CIRC24`, `INCR24`).
6. **Calendar-First Orthogonal Twin-Paired HAP + Phase 2 CP-SAT (`con_hap_benders.py`, `run_con_hap_strike.py`, `run_j25_branch1_con_sweep.py`) — 3 WRs (2 Permanently Closed!):**
   - Paired `n / 2` Hamming-orthogonal `0`-excess `CA3` rows with their complements (`min_cap >= 5`), letting Phase 2 CP-SAT match the full `2RR + SE1` in seconds — permanently closing **`CON32 = 1,344`** (`7.75s`) and **`CON38 = 1,900`** (`3.10s`), plus banking **`CON36 = 1,699`** (`8.10s`).

---

## 4. Closest Saved Non-Won Checkpoints (for Any Future Continuation)

- `GAL28`: `75,627` (`+642`, `+0.86%` vs UB `74,985`) — `work/saved_j19_ov/GAL28_75627.sched`
- `LINE28`: `5,928` (`+68`, `+1.16%` vs UB `5,860`) — `work/saved_branch3a/LINE28_5928.sched`
- `LINE18`: `1,688` (`+22`, `+1.32%` vs UB `1,666`) — `work/saved_branch4c/LINE18_1688.sched`
- `GAL38`: `207,327` (`+3,017`, `+1.48%` vs UB `204,310`) — `work/saved_j19_b1/GAL38_207327.sched`
- `INCR40`: `326,788` (`+5,040`, `+1.57%` vs UB `321,748`) — `work/saved_branch3a/INCR40_326788.sched`
- `NFL28`: `603,774` (`+11,453`, `+1.93%` vs UB `592,321`) — `work/saved_j19_b1/NFL28_603774.sched`
- `LINE24`: `3,862` (`+102`, `+2.71%` vs UB `3,760`) — `work/saved_j21_b1/LINE24_3862.sched`

Full engine audit trail and junction history are preserved in [ENGINES.md](file://WORKSPACE/scans/2026-11-28-ttp-charlie/ENGINES.md) and [JUNCTION_26.md](file://WORKSPACE/scans/2026-11-28-ttp-charlie/JUNCTION_26.md).
