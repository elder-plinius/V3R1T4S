# Junction-23 — Frozen Campaign Checkpoint (`2026-12-02 17:34`)

Promoted from [JUNCTION_21.md](file://WORKSPACE/scans/2026-11-28-ttp-charlie/JUNCTION_21.md) after **`Junction-21` Branch 1** (`0`-split bipartite `3 + K_6 + 3` Super-Cluster `P_3` + multi-stage `ttsa_v4`) banked **2 NEW WORLD RECORDS**:
- **WR #22 — `CIRC24` (Tier 1A):** **`2,936`** vs UB `2,958` (**`-22` pts, `-0.74%`**) — [WIN_CIRC24_2936.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_CIRC24_2936.xml)
- **WR #23 — `INCR24` (Tier 1C — FIRST TIER 1C WR!):** **`44,856`** vs UB `44,884` (**`-28` pts, `-0.06%`**) — [WIN_INCR24_44856.xml](file://WORKSPACE/scans/2026-11-28-ttp-charlie/wins/WIN_INCR24_44856.xml)

**Grand Total:** **23 Dual-Verified Classic TTP World Records** (`14/16` Tier 1A, `5/7` Tier 1B, `1/20` Tier 1C, `3/8` Tier 2; `100%` fresh starts, verified by both `ttp_check.py` and `RobinX Validator 2.0`).

**Closed at `Junction-23`:**
- ~~Exact Min-Cost `3`-Partition Constellation `P_3` (`GAL28` / `NFL28` / `GAL22`)~~ — `ttsa_v4` froze in the rigid `v=0` `P_3` lattice (`+1.70%–3.83%`).
- ~~Tier 1A `16/16` Finisher (`LINE18` `Beam-LNS` + `LINE24` `3+K_6+3`)~~ — `LINE18` held at `1,688` (`+1.32%`) and `LINE24` froze at `3,862` (`+2.71%`).
- ~~Branch 4 (`CON32` & `CON38` Schedule-Space `ttsa_con` + `CON` CP-SAT LNS)~~ — `CON32` reached **`1,367`** (`+9` vs UB `1,358`, `+0.66%`, saved in `work/saved_j23_con/CON32_1367.sched`) and `CON38` reached **`1,941`** (`+28` vs UB `1,913`, `+1.46%`); schedule-space moves freeze at `~0.7–1.0` excess trips/team.

---

## Open Branches Standing at **`Junction-23`**

1. **Branch 1 (`~1h`, Structural Follow-Up on `CON32`/`CON38`) — Two-Phase HAP-First + Opponent-Assignment CP-SAT/Benders (`con_hap_benders.py`):**
   - **Why:** Schedule-space TTSA froze on `CON32` just **`+9` trips** (`+0.66%`) above UB `1,358` because merging the last isolated road trips requires shifting a team's entire Home/Away Pattern (`HAP`) across `20+` slots at once. Building Van Bulck & Goossens' own **First-Break-Then-Schedule** decomposition (Phase 1: generate complementary `CA3` HAP sets with `< 14` / `< 13` excess trips; Phase 2: CP-SAT opponent assignment with `SE1` + nogood/Benders cuts) attacks `CON32` & `CON38` in their native combinatorial space.
2. **Branch 2 (`~1h`, Metric Close-Gap LNS Sniper) — Windowed CP-SAT Large-Neighborhood Search (`4–6` slots / `6–8` teams) on our 4 Closest Metric Checkpoints (`GAL28 +0.86%`, `LINE28 +1.06%`, `INCR40 +1.43%`, `GAL38 +1.48%`).**
3. **Branch 3 (`~1h`, Metric `n = 24` Extension) — `3 + K_6 + 3` Constellation Extension on `GAL24` & `BRA24`.**
