# REPRODUCE Skeptic Report: `go1-final-event-scopf-best-scores` (`Network_03`, scenario 55)

context: subagent (fresh Antigravity subagent)

## 1. Problem Definition Quoted from `source_docs/Challenge_1_Problem_Formulation.pdf`

From the official ARPA-E GO Competition Challenge 1 formulation (Updated April 9, 2019, `source_docs/Challenge_1_Problem_Formulation.pdf`):

- **Objective (Section 3.1, Eq. 1–7; Appendix D.1, Eq. 181–197 & Table 50):**
  > "The objective (for minimization) is the sum of generator real power output costs in the base case, and a weighted sum of soft constraint violation penalties in the base case and contingencies:"
  > $$c = \sum_{g \in G} c_g + \delta c^\sigma + \frac{1-\delta}{|\mathcal{K}|} \sum_{k \in \mathcal{K}} c_k^\sigma$$
  with base-case weight $\delta = 1/2$ (Eq. 181), convex piecewise-linear generator cost interpolation $c_g = \sum_{h \in H_g} c_{gh} t_{gh}$, $\sum_{h \in H_g} p_{gh} t_{gh} = p_g$, $t_{gh} \ge 0$, $\sum_{h \in H_g} t_{gh} = 1$ (Eq. 2–5), and 3-segment piecewise-linear soft-constraint penalties ($N = \{1,2,3\}$) on bus real/reactive power balance imbalances ($\sigma^{P\pm}, \sigma^{Q\pm}$), line apparent current rating violations ($\sigma^S_e$), and transformer apparent power rating violations ($\sigma^S_f$):
  - Segment 1: width $2\text{ MW/MVAR/MVA}$ ($2/\tilde{s}$ p.u.), slope $\$1{,}000/\text{unit-h}$ ($10^3 \tilde{s}$ USD/p.u.-h).
  - Segment 2: width $50\text{ MW/MVAR/MVA}$ ($50/\tilde{s}$ p.u.), slope $\$5{,}000/\text{unit-h}$ ($5\times 10^3 \tilde{s}$ USD/p.u.-h).
  - Segment 3: width $\infty$, slope $\$1{,}000{,}000/\text{unit-h}$ ($10^6 \tilde{s}$ USD/p.u.-h).

- **AC Power Flow & Soft Constraints (Sections 3.3–3.7, 3.9–3.13):**
  - Line flows (Eq. 38–41, 64–67) with $g_e = R/(R^2+X^2)$, $b_e = -X/(R^2+X^2)$, $b_e^{\text{CH}} = B$; line current ratings $\sqrt{(p_e^o)^2+(q_e^o)^2} \le R_e v_{i_e^o} + \sigma_e^S$ and $\sqrt{(p_e^d)^2+(q_e^d)^2} \le R_e v_{i_e^d} + \sigma_e^S$ (Eq. 52–54 base `RATEA`, Eq. 78–80 contingency `RATEC`).
  - Two-winding transformer flows (Eq. 42–45, 68–71) with $\tau_f = \text{WINDV1}/\text{WINDV2}$, $\theta_f = \text{ANG1}\cdot\pi/180$, magnetizing admittance $(g_f^M, b_f^M) = (\text{MAG1}, \text{MAG2})$; apparent power ratings $\sqrt{(p_f^o)^2+(q_f^o)^2} \le s_f + \sigma_f^S$ and $\sqrt{(p_f^d)^2+(q_f^d)^2} \le s_f + \sigma_f^S$ (Eq. 55–57 base `RATA1`, Eq. 81–83 contingency `RATC1`).
  - Nodal real and reactive power balance with fixed shunts $(g_i^{\text{FS}}, b_i^{\text{FS}})$ and continuous controllable shunts $b_i^{\text{CS}}$ (Eq. 46–51, 72–77).

- **Hard Constraints & Evaluation Tolerance (Sections 3.2, 3.8, 3.14–3.15; Appendix F.1 & G.4):**
  > "Check bounds (32, 33, 34, 35, 36, 37, 58, 59, 60, 61, 62, 63) on $v_i, p_g, q_g, b_i^{\text{CS}}, v_{ik}, p_{gk}, q_{gk}, b_{ik}^{\text{CS}}$. If any violation $> 10^{-4}$ is found, then the solution is deemed infeasible."
  > "Compute $p_{gk}$ from (84, 86), overwriting the value provided in the solution file. These computed values of $p_{gk}$ are used in assessing power balance constraints."
  > "Check generator reactive power contingency response using the min/max constraints (94, 95)... If any violation $> 10^{-4}$ is found then the solution is deemed infeasible."
  - Base bounds: $\underline{v}_i \le v_i \le \overline{v}_i$ (`NVLO`/`NVHI`), $\underline{p}_g \le p_g \le \overline{p}_g$ and $\underline{q}_g \le q_g \le \overline{q}_g$ for $g \in G$, $p_g = q_g = 0$ for $g \in \mathcal{G}\setminus G$, and $\underline{b}_i^{\text{CS}} \le b_i^{\text{CS}} \le \overline{b}_i^{\text{CS}}$.
  - Contingency bounds: `EVLO`/`EVHI` for $v_{ik}$, active bounds for $g \in G_k$, zero output for $g \in \mathcal{G}\setminus G_k$, and $\underline{b}_i^{\text{CS}} \le b_{ik}^{\text{CS}} \le \overline{b}_i^{\text{CS}}$.
  - Real-power contingency response: $p_{gk} = p_g$ for $g \in G_k \setminus G_k^P$ (Eq. 84); $p_{gk} = \Pi_{[\underline{p}_g, \overline{p}_g]}(p_g + \alpha_g \Delta_k)$ for $g \in G_k^P = \{g \in G_k : a_{i_g} \in A_k\}$ (Eq. 86, 198–199).
  - Reactive-power PV/PQ complementarity (Eq. 94–95): $\forall k \in \mathcal{K}, g \in G_k$,
    - `qvg1`: $\min(\max(0, v_{i_g} - v_{i_g k}), \max(0, \overline{q}_g - q_{gk})) = 0$,
    - `qvg2`: $\min(\max(0, v_{i_g k} - v_{i_g}), \max(0, q_{gk} - \underline{q}_g)) = 0$.

- **Success Criterion (from `CLAIM.md`):**
  Zero hard-constraint infeasibility (`infeas = 0`) under untouched `official_evaluator/evaluation.py` (passing the `data/examples/case2` smoke test) and objective strictly below the row's workbook `best score` by more than $10^{-6} \cdot |\text{best}|$.

## 2. Saved Artifact Integrity & Instance Verification

All claimed SHA-256 digests and sizes in `CLAIM.md` were independently recomputed and matched verbatim:

| File (relative to `claim/`) | Size (bytes) | SHA-256 Match |
|---|---:|---|
| `object/solution1.txt` | 57,169 | Exact (`9fe3578bb590754e...`) |
| `object/solution2.txt` | 5,725,842 | Exact (`c73228bf8f415a74...`) |
| `object/solution2.txt.xz` | 942,436 | Exact (`f06d43d8e2638178...`) |
| `official_evaluator/evaluation.py` | 151,186 | Exact (`8d5d3dd1a97605f0...`) |
| `official_evaluator/data.py` | 175,807 | Exact (`510b29433d052067...`) |
| `data/C1_E4_scenario_results_20200106.xlsx` | 325,346 | Exact (`cff10169df2cefa8...`) |
| `source_docs/Challenge_1_Problem_Formulation.pdf` | 575,947 | Exact (`3e577a424879a02b...`) |

- **Lossless `.xz` round-trip:** Decompressing `object/solution2.txt.xz` in memory via Python `lzma` yielded 5,725,842 bytes with SHA-256 `c73228bf8f415a743fd4b5f03769c4e65136281863dc8eb70965ec6ecb88b9e1`, byte-for-byte identical to `object/solution2.txt`.
- **Real-Time (`data/real_time_scenario_55`) vs Offline (`data/offline_scenario_55`) identity:**
  - `case.rop`, `case.con`, and `case.inl` are byte-identical (`cmp` exit 0).
  - Line-by-line inspection of `case.raw` (3,040 lines each) and independent parsing confirmed **0 differing optimization-model parameters**. The 951 differing lines occur exclusively in starting-point hint fields (`VM`, `VA` on 793 buses; `PG`, `QG` on 123 generators; `BINIT` on 35 switched shunts), which Appendix D.4 confirms do not enter the formulation or evaluation.

## 3. Workbook Verification (`data/C1_E4_scenario_results_20200106.xlsx`)

Read directly with `openpyxl(..., data_only=True)` across both sheets (`Division 1` and `Division 2`). Scanning every row found exactly one row for `Network_03` scenario `55` on each sheet (row 29):

- **Division 1 (`Network_03R-200`, scenario 55, row 29):**
  - `best score` = `259244.645883487`, `by team` = `gravityx`, `slack score` = `14026804794.4903`.
  - Independent minimum across all 26 team score columns on row 29 = `259244.645883487` (`gravityx`), matching `best score` identically.
- **Division 2 (`Network_03O-200`, scenario 55, row 29):**
  - `best score` = `257225.282147072`, `by team` = `Lehigh University`, `slack score` = `14026804794.4903`.
  - Independent minimum across all 26 team score columns on row 29 = `257225.282147072` (`Lehigh University`), matching `best score` identically.
- **Lower bar (`min(D1, D2)`):** `257225.282147072`; required threshold `bar - 1e-6 * |bar|` = `257225.024921790`.

## 4. Untouched Official Evaluator & Determinism Check

Running untouched `official_evaluator/evaluation.py` (injecting only the NumPy 2 compatibility alias `np.float_ = np.float64` without modifying `evaluation.py`, and confirming `hard_constr_tol = 1e-4`, `base_case_penalty_weight = 0.5`, and penalty blocks `[2.0, 50.0]` / `[1000.0, 5000.0, 1000000.0]` are unmodified):

1. **Smoke test (`data/examples/case2`, `sol1.txt`, `sol2.txt`):**
   - `obj = 87932692.73915075`, `cost = 4857.045947343127`, `pen = 87927835.6932034`, `max_obj_viol = 1.75294113159`, `max_nonobj_viol = 0.0`, `infeas = 0`.
2. **Division 1 (`data/real_time_scenario_55`, `Network_03R-200`, scenario 55) — run twice:**
   - Run 1 & Run 2: `obj = 257020.10224295082`, `cost = 256964.10807547093`, `pen = 55.994167479890166`, `max_obj_viol = 0.020000000011596963`, `max_nonobj_viol = 7.000178214866537e-12`, `infeas = 0`.
   - Determinism: Run 1 and Run 2 produced bit-for-bit identical summaries and identical 101-row `detail.csv` outputs.
3. **Division 2 (`data/offline_scenario_55`, `Network_03O-200`, scenario 55) — run twice:**
   - Run 1 & Run 2: bit-for-bit identical summary and 101-row `detail.csv` to Division 1 (`obj = 257020.10224295082`, `infeas = 0`, `max_nonobj_viol = 7.000178214866537e-12`).

## 5. Independent From-Scratch Verification (Base Case + All 100 Contingencies)

Before reading any code in `checker/`, I implemented an independent from-scratch parser (`case.raw`, `case.rop`, `case.inl`, `case.con`, `solution1.txt`, `solution2.txt`) and full SCOPF evaluator strictly from `source_docs/Challenge_1_Problem_Formulation.pdf`.

- **Network & completeness checks:** 793 buses, 214 generators (99 active in base case), 770 active lines, 143 active two-winding transformers, 100 contingencies, 0 zero-rating branches. Every bus, generator, and contingency appears exactly once with exact ID/label matches in `object/solution1.txt` and `object/solution2.txt`. All ROP piecewise-linear cost curves were verified strictly increasing in $p$ and convex.
- **Exhaustive evaluation across base case + all 100 contingencies (101 states total):**
  - Independent `obj` = `257020.102242761845` vs Official `257020.102242950816` (difference `1.890e-07` USD/h, relative `7.35e-13`, attributable to floating-point summation order across 793 buses × 101 states scaled by $10^5$ USD/p.u.).
  - Independent `cost` = `256964.108075471100` vs Official `256964.108075470926` (difference `1.746e-10` USD/h).
  - Independent `pen` = `55.994167290750` vs Official `55.994167479890` (difference `1.891e-07` USD/h).
  - Independent RT vs OF: identical (`0` model diffs).
- **Row-by-row cross-check across all 101 rows (`base` + 100 contingencies) vs `evaluation.py` `detail.csv`:**
  - `vmax-val`, `vmin-val`, `bmax-val`, `bmin-val`, `pgmax-val`, `pgmin-val`, `qgmax-val`, `qgmin-val`: all `0.000e+00` in both official and independent evaluators (`max_diff = 0.0`).
  - `qvg1-val`: max `7.000178e-12` p.u. (`max_diff = 0.0`).
  - `qvg2-val`: max `6.999956e-12` p.u. (`max_diff = 0.0`).
  - All hard constraints across all 101 states have maximum violation `7.000178e-12` p.u., more than 7 orders of magnitude below the `1e-4` p.u. feasibility tolerance.
  - Active-power contingency participation projection: max $|p_{gk}^{\text{file}} - p_{gk}^{\text{proj}}|$ across all 214 generators × 100 contingencies is `1.010e-14` p.u. (machine precision).
  - Soft-constraint residuals (`pbal-val`, `qbal-val`, `lineomax-val`, `linedmax-val`, `xfmromax-val`, `xfmrdmax-val`): max discrepancy vs official evaluator across all 101 rows is `1.023e-12` p.u. (`pbal` `6.82e-13`, `line` `2.22e-15`, `xfmr` `0.0`). Weighted soft penalty is `0.013521` USD/h in the base case and `55.980646` USD/h across the 100 contingencies (concentrated in 5 contingencies using first-tier $\le 0.02$ p.u. soft slacks, priced at \$1,000/unit-h per Table 50; 95 contingencies have weighted penalty $< 1.5\times 10^{-4}$ USD/h).
  - **Independent $c^{\text{slack}}$ cross-check (Appendix D.3):** Evaluating the midpoint slack construction from scratch yielded `14026804794.489765` vs the workbook's `14026804794.4903` (relative difference `3.8e-14`), independently confirming scenario and penalty-model fidelity.

## 6. Margin vs Competition Bars & `REPRODUCE.md` Verification

- **Vs Division 1 (`Network_03R-200`, `gravityx`):** `259244.645883487 - 257020.102242951 = 2224.543640536` USD/h (`8.580866e-03` relative, $> 10^{-6}$).
- **Vs Division 2 (`Network_03O-200`, `Lehigh University`):** `257225.282147072 - 257020.102242951 = 205.179904121` USD/h (`7.976662e-04` relative, $> 10^{-6}$).
- **`REPRODUCE.md` commands:**
  - Running `checker/check_official.py` from `claim/` exited with code `0`, matched every expected line in `REPRODUCE.md`, and printed `PASS`.
  - Running `checker/rawdiff.py data/real_time_scenario_55/case.raw data/offline_scenario_55/case.raw` printed `other differing records: 0`, and `cmp` on `case.rop`, `case.con`, and `case.inl` all exited `0`.

Every claimed number, constraint, hash, determinism check, workbook bar, and reproduction command verified cleanly with no discrepancies.

pass: true
