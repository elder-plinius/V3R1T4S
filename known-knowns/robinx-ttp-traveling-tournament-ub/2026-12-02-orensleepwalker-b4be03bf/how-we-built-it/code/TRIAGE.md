# TTP Classic Board Mathematical Triage (`87 / 118` Open Rows)

Generated `2026-11-28` via [board_triage.py](file://WORKSPACE/scans/2026-11-28-ttp-charlie/board_triage.py) → full per-instance dataset in [triage_87.json](file://WORKSPACE/scans/2026-11-28-ttp-charlie/triage_87.json).

For every open classic instance (`2RR, C, ∅ | CA3, SE1 | TR`), we computed:
1. **Exact Independent Team-Tour Lower Bound (`ILB`):** Exact minimum-cost partitioning of each team's `n - 1` away games into `≤ 3`-city road trips (via `O(n)` 1D DP on `LINE`/`INCR` and vectorized HiGHS MILP on general metric graphs).
2. **Effective Lower Bound (`eff_lb = max(board_lb, ILB)`) & Effective Gap (`(target_ub - eff_lb) / eff_lb`):** Tests whether any large board gap is merely an artifact of a weak posted LB vs genuine UB fat.
3. **Scalar Trip & Submission Forensics:** Excess away trips above the theoretical minimum `n · ceil((n - 1) / 3)`, breakdown of `[1-game, 2-game, 3-game]` road trips in the posted record XML, and full contributor history from `raw/hist/*.html`.

---

## 1. Three Key Findings from the Triage

1. **Zero "Fake LB" Gaps — All `11` Group-1 Spike Outliers (`10.5%–15.5%`) Are Pure UB Fat Caused by Excess Singleton Trips:**
   - Across all `87` open instances, `ILB ≤ board_lb` everywhere (`eff_lb == board_lb` on all `87` rows, and `board_lb == ILB` to the exact integer on `79 / 87` rows!). That means the `n - 1 ≡ 1 (mod 3)` mandatory singleton trip per team at `n = 14, 20, 26, 32, 38` is **already priced into `board_lb`**.
   - Why do `LINE20/26/32/38`, `INCR20/26/32/38`, and `CIRC26/32/38` jump to **`10.51%–15.47%`** above `ILB` while `n = 22, 28, 34, 40` sit at **`4.93%–8.72%`**?
   - The trip-length breakdown `[t1, t2, t3]` exposes the culprit immediately: Van Bulck's 2019 `ModifiedCircle` initializer + 2024 SA shattered `n ≡ 2 (mod 6)` schedules into **2x–3.5x too many 1-game and 2-game trips**:
     - `LINE26` (`n=26`, `15.47%` gap): theoretical floor is `26` singleton trips + `208` 3-game trips (`234` total). Van Bulck's schedule uses **`279` trips (`+45` excess trips: `60` singletons, `67` 2-game, only `152` 3-game)**!
     - `LINE32` / `INCR32` (`n=32`, `12.15%` / `11.90%` gap): **`+74` excess trips (`103–105` singletons!)**, compared to only `+50` excess trips (`53` singletons, `5.22%` gap) on larger `LINE34`!
     - `INCR38` / `LINE38` (`n=38`, `11.34%` / `12.16%` gap): **`+91` / `+74` excess trips**, compared to `+59` / `+60` (`5.08%–5.23%` gap) on larger `INCR40` / `LINE40`!
2. **`BRA24` Belongs with Group 1 ("43 Untouched Rows"):**
   - History inspection shows `BRA24` (`n=24`, `eff_gap = 6.23%`, `+35` excess trips) has **never** been attacked by outside researchers — its history has only `2` entries (`2019` initial seed `538,866` by Van Bulck & Gianni → `2024` Van Bulck SA `499,804`), identical to `LINE`, `INCR`, and `CIRC22–40`.
   - By contrast, the other `8` Group 2 rows (`NFL28` and `GAL22/24/28/32/34/38/40`) each have **`7–12` historical records across `6–9` independent research groups** (Langford, Urrutia & Ribeiro, Goerigk & Westphal, Hirano/Abe/Imahori, Uthus), though `GAL32` (`9.90%` gap, `+47` excess trips) and `GAL38` (`8.02%` gap, `+59` excess trips) exhibit the exact same `n ≡ 2 (mod 6)` degradation as Group 1!
3. **Clear Skip Verification on Groups 3, 4, and 5 (`36` rows):**
   - **Group 3 (`13` rows, Frohner 2022 `parbeam`):** Tight (`1.09%–4.76%` at `n=12..14`, `5.76%–7.75%` at `n=16..22` with `6–14` contested records).
   - **Group 4 (`13` rows, Literature Bar):** Unvalidated 2006–2018 literature UBs already sit `1.93%–4.88%` from `ILB` on `NL12–16` / `NFL16–20`; useful strictly as a `5`-minute calibration yardstick (`NL16` board XML `271,476` vs lit `261,687`).
   - **Group 5 (`10` rows, Tiny + `CON`):** `LINE6/8` and `INCR6/8` were solved by Brandão & Pedroso's exact MIP (`n=6, 8` parity forces `2–4` excess trips above `ILB`, so `84 / 250 / 164 / 652` are very likely global optima); `CON18–38` have `2–14` point (`0.40%–1.04%`) break-count gaps.

---

## 2. Priority Attack Tiers (`43` Untouched + `8` Contested Van Bulck Rows)

### Tier 1A — Prime Gap-Spike & High-Slack Untouched Rows (`16` instances, `8.7%–15.5%` True Gap)
Highest expected win rate and largest margin per CPU-minute; zero outside competition (`hist` = Van Bulck only):

| Rank | Instance | `n` | `(n-1)%3` | `ILB` (`=LB`) | Target UB | True Gap (`%`) | Excess Trips | `[1-trip, 2-trip, 3-trip]` |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | **`LINE26`** | 26 | 1 | 4,356 | 5,030 | **`674` (`15.47%`)** | +45 | `[60, 67, 152]` |
| 2 | **`CIRC26`** | 26 | 1 | 3,380 | 3,882 | **`502` (`14.85%`)** | +37 | `[52, 59, 160]` |
| 3 | **`LINE20`** | 20 | 1 | 2,044 | 2,320 | **`276` (`13.50%`)** | +26 | `[43, 32, 91]` |
| 4 | **`INCR20`** | 20 | 1 | 20,440 | 22,994 | **`2,554` (`12.50%`)** | +26 | `[42, 34, 90]` |
| 5 | **`INCR26`** | 26 | 1 | 56,628 | 63,536 | **`6,908` (`12.20%`)** | +47 | `[68, 57, 156]` |
| 6 | **`LINE38`** | 38 | 1 | 13,156 | 14,756 | **`1,600` (`12.16%`)** | +74 | `[98, 102, 368]` |
| 7 | **`LINE32`** | 32 | 1 | 7,964 | 8,932 | **`968` (`12.15%`)** | +74 | `[103, 80, 243]` |
| 8 | **`INCR32`** | 32 | 1 | 127,424 | 142,592 | **`15,168` (`11.90%`)** | +74 | `[105, 76, 245]` |
| 9 | **`CIRC32`** | 32 | 1 | 6,144 | 6,862 | **`718` (`11.69%`)** | +51 | `[76, 65, 262]` |
| 10 | **`INCR38`** | 38 | 1 | 249,964 | 278,322 | **`28,358` (`11.34%`)** | +91 | `[127, 95, 363]` |
| 11 | **`CIRC38`** | 38 | 1 | 10,108 | 11,170 | **`1,062` (`10.51%`)** | +56 | `[75, 94, 381]` |
| 12 | **`LINE18`** | 18 | 2 | 1,512 | 1,666 | **`154` (`10.19%`)** | +15 | `[18, 27, 78]` |
| 13 | **`CIRC24`** | 24 | 2 | 2,688 | 2,958 | **`270` (`10.04%`)** | +22 | `[27, 36, 151]` |
| 14 | **`INCR18`** | 18 | 2 | 13,608 | 14,856 | **`1,248` (`9.17%`)** | +18 | `[22, 28, 76]` |
| 15 | **`INCR10`** | 10 | 0 | 1,440 | 1,570 | **`130` (`9.03%`)** | +10 | `[11, 8, 21]` |
| 16 | **`LINE24`** | 24 | 2 | 3,456 | 3,760 | **`304` (`8.80%`)** | +25 | `[28, 43, 146]` |

### Tier 1B — Small Untouched Rows (`7` instances, `n = 10..16`, `4.4%–7.3%` True Gap)
Tiny search spaces (`90–240` games total) where fast C++ TTSA + exact CP-SAT rolling windows can approach true optimality:
- `LINE14` (`7.30%`), `INCR14` (`6.72%`), `LINE12` (`6.67%`), `LINE16` (`5.56%`), `INCR16` (`5.32%`), `LINE10` (`4.86%`), `INCR12` (`4.44%`).

### Tier 1C — Remaining Medium/Large Untouched Rows (`20` instances, `n = 22..40`, `4.9%–8.7%` True Gap)
Includes `BRA24` (`6.23%`, untouched outside Van Bulck) plus `19` Group 1 rows:
- `CIRC22` (`8.72%`), `LINE28` (`8.52%`), `INCR24` (`8.23%`), `CIRC36` (`7.80%`), `CIRC28` (`7.77%`), `CIRC30` (`7.25%`), `LINE30` (`6.73%`), `INCR22` (`6.58%`), `LINE22` (`6.55%`), `LINE36` (`6.55%`), `INCR30` (`6.53%`), `INCR28` (`6.38%`), **`BRA24` (`6.23%`)**, `INCR36` (`6.01%`), `CIRC34` (`5.45%`), `INCR34` (`5.44%`), `INCR40` (`5.23%`), `LINE34` (`5.22%`), `LINE40` (`5.08%`), `CIRC40` (`4.93%`).

### Tier 2 — Contested Van Bulck SA Rows (`8` instances, `5.55%–9.90%` True Gap)
Best targets here are the two `n ≡ 2 (mod 6)` gap-spike rows **`GAL32` (`9.90%`, `+47` excess trips)** and **`GAL38` (`8.02%`, `+59` excess trips)**, followed by `GAL24` (`6.98%`), `GAL22` (`6.83%`), `GAL28` (`6.83%`), `GAL34` (`6.11%`), `GAL40` (`5.69%`), and `NFL28` (`5.55%`).

### Tier 3 (Skip / Defer — `36` instances)
- **Group 3 (`13` Frohner beam-search rows):** `CIRC12–20`, `GAL12–20`, `NFL22`, `SUP12/14`.
- **Group 4 (`13` literature-bar rows):** `NL12–16`, `NFL16/18/20/24/26/30/32`, `GAL26/30/36` *(use `NL16` solely as a 2-minute calibration benchmark against Van Bulck's `271,476` XML)*.
- **Group 5 (`10` tiny/CON rows):** `LINE6/8`, `INCR6/8`, `CON18/24/30/32/36/38`.
