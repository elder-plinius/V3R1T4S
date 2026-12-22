# Criterion Skeptic Verdict

context: subagent (fresh self context)
confirmed_scope: Partial win p1 is confirmed for the single N = 223 cluster in object/mdz_223.xyz as a certified modified-Dzugutov local minimum with 30-digit polished energy -593.92414488825532626 (3.405897 below the re-fetched CCD table row -590.518248, 3.405897 below polished posted 223, and 3.138298 below data/tv_223.xyz at -590.78584647) exhibiting an A15-type Frank-Kasper polytetrahedral packing motif, while the full success criterion is not claimed or met because the required Google Scholar search was not performed.

## Clause-by-Clause Literal Audit

### 1. Full Success Criterion
- **Status:** **NOT MET** (and explicitly **not claimed** in `CLAIM.md`).
- **Reason:** The verbatim success criterion requires `E*` to be strictly lower by at least `1e-4` *"than any value found by an arXiv/Google Scholar search for that potential's clusters."* While `data/arxiv_dzugutov.xml` (36 arXiv entries) was checked, `CLAIM.md` discloses that Google Scholar was **not searched** (and GitHub code search was not searched). Literally, an unsearched mandatory clause fails the full criterion.

### 2. Partial Win `p1`
Verbatim clause: *"A certified improvement for the modified-Dzugutov potential at N in 101..250 (the largest, least-revisited range) counts as the primary realistic win; report it with the structural motif (icosahedral network type)."*

Every technical and evidentiary clause was checked independently against files in `claim/`:

1. **Exact potential & calibration (`<= 1e-6`):**
   - `data/Dzugutov_potential.html` defines the modified Dzugutov parameters `A = 3.00`, `B = 2.109`, `a = 1.65`, `b = 1.94`, `c = 0.52`, `d = 0.55`, `m = 4`.
   - Independent Python evaluation against `data/mDzugutov_table.html` across 12 representative sizes (`10, 20, 38, 55, 75, 100, 125, 150, 175, 200, 223, 250`) gave a maximum absolute energy discrepancy of `4.98e-7 < 1e-6`, and across all `248` posted files extracted from `data/mDzugutov_all.tar` gave a maximum discrepancy of `9.95e-7 < 1e-6` (`0` failures).
   - `SHA256SUMS` passed for all 33 listed files in `claim/`.

2. **Target range & non-bundled single object:**
   - `object/mdz_223.xyz` contains `N = 223` particles (`223` in `101..250`), all finite coordinates, minimum inter-particle distance `d_min = 0.998800`.
   - No other sizes are bundled into the claim; same-author public PRs (`data/public_same_author_195.xyz`, `data/public_same_author_231.xyz`, `data/public_same_author_246.xyz`) and unsubmitted/unpanelled states (`data/unsubmitted_same_author_*`) are disclosed separately and excluded.

3. **Certified local minimum (`|g| < 1e-10`, 6 zero modes, 0 negative modes):**
   - As stored in `object/mdz_223.xyz` (12-decimal coordinates), independent 30-digit `mpmath` evaluation yields `E = -593.92414488825532626` (`float64`: `-593.924144888255114`) with `|g| = 9.714e-10` due to `.xyz` decimal rounding. One 30-digit `mpmath` Newton polish step reduces `|g|` to `1.636e-21 < 1e-10` at the unchanged 20-digit energy `-593.92414488825532626`.
   - Independent double-precision Hessian verification (both exact analytical Hessian and `h = 1e-5` central-difference Hessian) yields **6** near-zero modes (`|lambda| < 1e-6`), **0** negative eigenvalues (`lambda < -1e-6`), and `lambda_7 = 5.95912501`.

4. **Strict improvement (`>= 1e-4`) over live table, polished posted file, and known public/disclosed objects:**
   - **Live table & re-fetch:** `data/mDzugutov_table.html` and `data/mDzugutov_table_refetch.html` are byte-identical (sha256 `68d9e0face9713fba7cb3cf45d447a0c26ea5a6e9a3c72436419dbcb3ac82c2f`) and report `N = 223: -590.518248`. Improvement: `3.405897 >> 1e-4`.
   - **Posted point file (`223` from `data/mDzugutov_all.tar`):** Evaluates to `-590.5182477602` (`|g| = 9.97e-4`) and polishes in double precision (`6` zero modes, `0` negative modes) to `-590.5182477878` (`|g| = 1.08e-5`), still `3.405897 >> 1e-4` above `object/mdz_223.xyz`. (Posted `223` does not trigger partial win `p2`.)
   - **Public baselines:** Lowest known public `N = 223` cluster in `data/tv_223.xyz` evaluates to `-590.7858464717` (`|g| = 3.07e-13`, `6` zero modes, `0` negative modes), `3.138298` above `object/mdz_223.xyz`. Checked `data/arxiv_dzugutov.xml`, `data/gh_repos.json`, and `data/zenodo.json` (plus `data/zenodo_25502317_N188.xyz`, `data/tv_222.xyz`): no lower `N = 223` modified-Dzugutov energy appears.
   - **Same-author prior/sister objects:** `data/unsubmitted_same_author_mdz_223.xyz` evaluates to `-591.4803992172` (`2.443746` higher). Public same-author PRs #1525 (`N = 195`), #1524 (`N = 231`), and #1530 (`N = 246`) are at different sizes, and `data/edit_bars_223.txt` records that beams and subset edits from them reach `-593.41294448` at best (`0.511200` higher).

5. **Structural motif (`icosahedral network type`):**
   - Independent check of `object/mdz_223.xyz` reproduces the reported Frank-Kasper A15-type polytetrahedral motif (a classic icosahedral-network / Kasper-polyhedra packing, consistent with `data/Dzugutov.html`'s characterization of Dzugutov clusters):
     - Coordination census (cutoff `1.45`): `Z12 = 47`, `Z13 = 0`, `Z14 = 47`, `Z15 = 8`, `Z16 = 0` (plus `121` lower-coordinated surface atoms), `Rg = 2.987` (`2.986740`), sharply distinct from posted `223` (`Z12 = 75`, `Z13 = 20`, `Z14 = 1`, `Z15 = 1`, `Z16 = 16`, `Rg = 3.048`).
     - `code/tile_id.py`: `6` columns (`>= 3` atoms, `33` axis bonds), `7` edges (mean length `1.999`), `2` squares, `0` triangles.
     - `code/align_crystal.py`: `190 of 223` atoms matched one-to-one within `0.30` to bulk `A15` (max deviation `0.169`) vs `158 of 223` to `sigma` (max deviation `0.248`).
     - `code/align_objects.py`: `210 of 223` overlap with `data/public_same_author_246.xyz`, `169 of 223` with `data/public_same_author_231.xyz`, and `85 of 223` with `data/tv_223.xyz`.

6. **Hidden quantifiers, stretched definitions, and null model:**
   - No hidden quantifier or stretched definition found. The null-model / baseline check is satisfied by direct deterministic evaluation of explicit coordinates (`object/mdz_223.xyz`) against the re-fetched CCD table and polished posted file, and `CLAIM.md` candidly discloses that a fresh 120 s tiling-only search reaches `-591.66390435` (weakness of the CCD row), which `object/mdz_223.xyz` still beats by `2.260241`.
   - The `p1` win is genuine and non-subsumed within the verified evidence scope (`N = 223` under partial win `p1` only).

pass: true
