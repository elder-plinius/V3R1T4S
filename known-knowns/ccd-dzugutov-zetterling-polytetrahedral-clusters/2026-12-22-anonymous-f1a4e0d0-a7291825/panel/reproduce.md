context: subagent (fresh self context)

# Reproducibility Verification Report

## 1. Integrity and Potential Definition

- **SHA256 verification**: `shasum -a 256 -c SHA256SUMS` passed for all 33 listed files (`CLAIM.md`, `REPRODUCE.md`, 8 files in `code/`, 22 files in `data/`, and `object/mdz_223.xyz`).
- **Quoted potential definition** (`data/Dzugutov_potential.html`):
  ```
  V(r) = A(r^-m - B) exp(c / (r - a)) Theta(a - r) + B exp(d / (r - b)) Theta(b - r)
  ```
  where `Theta(x)` is `0` for `x < 0` and `1` otherwise, with modified parameters `A = 3.00`, `B = 2.109`, `a = 1.65`, `b = 1.94`, `c = 0.52`, `d = 0.55`, `m = 4`, and `E = sum_{i < j} V(r_{ij})`.

## 2. Independent Checker Calibration (All 248 Posted Point Files)

An independent checker (`checker_core.py`, using analytical derivatives verified against central finite differences on `object/mdz_223.xyz` with `max_grad_err = 5.686e-08`, `max_hess_err = 2.700e-08`) was run on all 248 posted point files extracted from `data/mDzugutov_all.tar` (`N = 3..250`):

- `data/mDzugutov_table.html` and `data/mDzugutov_table_refetch.html` are byte-identical (`cmp -s`), containing 248 entries (`N = 223` energy `-590.518248`).
- Across all 248 posted files:
  - `max |E_calc - E_table| = 9.953e-07` (at `N = 32`), with **0** files exceeding `1e-6`.
  - `max |E_calc - E_header| = 4.991e-11` (at `N = 91`).

## 3. Energy, 40-Digit Polish, Determinism, and Hessian of `object/mdz_223.xyz`

- **Double precision (`float64`)**:
  - `N = 223`, `E = -593.924144888255000`, `|g|_2 = 9.714196e-10`, `max|g_i| = 1.177197e-10`.
  - Analytical `669 x 669` Hessian eigenvalues: 6 near-zero modes (`|lambda| < 1e-6`: `[-5.74844608e-13, 1.51494608e-13, 3.47323533e-13, 5.05069823e-13, 6.77359521e-13, 1.02932710e-12]`), 0 negative modes (`lambda <= -1e-6`), `lambda_7 = 5.9591250069`, `lambda_max = 312.435799`.
- **40-digit `mpmath` polish (`checker_mpmath.py`, `mp.dps = 40`, cutoff `2.1` with 2933 active pairs)**:
  - Initial 40-digit evaluation: `E = -593.9241448882553262583940384`, `|g| = 9.71425e-10`.
  - Polish Run 1: `E = -593.924144888255326258397201`, `|g| = 7.35347e-14` (`< 1e-10`), max coordinate shift from `object/mdz_223.xyz` is `5.31604e-13`.
  - Polish Run 2 (determinism): `E = -593.924144888255326258397201`, `|g| = 7.35347e-14`, `|E1 - E2| = 0.0`, `max|x1 - x2| = 0.0`.
  - Polished coordinates in `float64` Hessian: `E = -593.924144888255114`, `|g| = 2.869e-13`, 6 near-zero modes (`[-1.13977904e-12, -7.68752950e-13, -9.28008998e-14, 1.59056282e-14, 9.02938576e-14, 2.16759260e-13]`), 0 negative modes, `lambda_7 = 5.95912501`.

## 4. Margins and Comparison Structures

- **Table row (`data/mDzugutov_table.html`, `data/mDzugutov_table_refetch.html`, `N = 223`)**: `-590.518248`; margin `E_table - E_claim = 3.405896888255` (`3.405897 >= 1e-4`).
- **Posted `223` (`data/mDzugutov_all.tar`)**:
  - Raw: `E = -590.518247760214`, `|g| = 9.966e-04`, margin `3.405897128041`.
  - `float64` L-BFGS-B polished: `E = -590.518247787820`, `|g| = 1.605e-05` (6 zero modes, 0 negative modes), margin `3.405897100435`.
  - 40-digit `mpmath` polished: `E = -590.51824778782167875`, `|g| = 1.6966e-9`, margin `3.40589710043365` (`>= 1e-4`).
- **Lowest known public `N = 223` (`data/tv_223.xyz`)**:
  - Raw/polished: `E = -590.785846471678`, `|g| = 3.105e-13`, margin `3.138298416577` (`3.138298 >= 1e-4`).
- **Other `data/` structures verified**:
  - `data/tv_222.xyz` (`N = 222`): `E = -588.5149298343`, `|g| = 2.920e-13`
  - `data/public_same_author_195.xyz` (`N = 195`): `E = -515.4437403990`, `|g| = 2.303e-13`
  - `data/public_same_author_231.xyz` (`N = 231`): `E = -616.7714560237`, `|g| = 2.997e-13`
  - `data/public_same_author_246.xyz` (`N = 246`): `E = -658.3523668105`, `|g| = 3.071e-13`
  - `data/zenodo_25502317_N188.xyz` (`N = 188`): `E = -493.0641289510`, `|g| = 7.138e-13`
  - `data/unsubmitted_same_author_mdz_212.xyz` (`N = 212`): `E = -560.7143375700`, `|g| = 2.734e-13`
  - `data/unsubmitted_same_author_mdz_223.xyz` (`N = 223`): `E = -591.4803992172`, `|g| = 2.904e-13`
  - `data/unsubmitted_same_author_mdz_241.xyz` (`N = 241`): `E = -642.9177779596`, `|g| = 3.105e-13`
  - `data/unsubmitted_same_author_mdz_249.xyz` (`N = 249`): `E = -665.9371839454`, `|g| = 4.920e-13`
  - `data/unsubmitted_same_author_unpanelled_212` (`N = 212`): `E = -562.3999511731`, `|g| = 8.194e-09`
  - `data/unsubmitted_same_author_unpanelled_241` (`N = 241`): `E = -643.8476408937`, `|g| = 6.960e-09`
  - `data/unsubmitted_same_author_unpanelled_249` (`N = 249`): `E = -666.5921211453`, `|g| = 6.405e-09`

## 5. Independent Motif, Crystal Alignment, and Overlap Verification

- **Coordination at cutoff `1.45` and `Rg`** (`checker_motif.py`):
  - `object/mdz_223.xyz`: `Z12 = 47, Z13 = 0, Z14 = 47, Z15 = 8, Z16 = 0` (`121` atoms `< 12`), `Rg = 2.986740` (`2.987`).
  - Posted `223`: `Z12 = 75, Z13 = 20, Z14 = 1, Z15 = 1, Z16 = 16` (`110` atoms `< 12`), `Rg = 3.047922` (`3.048`).
  - `data/tv_223.xyz`: `Z12 = 74, Z13 = 20, Z14 = 2, Z15 = 0, Z16 = 16` (`111` atoms `< 12`), `Rg = 3.055742`.
- **Columns and tiling** (`checker_columns.py`, short bonds `< 1.08`, axis alignment `cos > 0.985`):
  - `33` aligned axis bonds forming `6` columns of `>= 3` atoms.
  - Projected column graph with edge window `(1.75, 2.35)`: `7` edges of mean length `1.998973` (`1.999`), `2` squares, `0` triangles.
- **Bulk crystal rigid alignments within `0.30`** (`checker_motif_detail.py`):
  - Bulk A15 (`Pm-3n`): `190/223` matched (`rmsd = 0.0785`, `a0 = 2.030`), matching `CLAIM.md` (`190`).
  - Bulk sigma (`P4_2/mnm`): `160/223` matched (`rmsd = 0.1404`, `a = 3.900`, `c = 2.009`), exceeding the `158` lower bound in `CLAIM.md`.
- **Object rigid overlaps within `0.30`** (`checker_overlap.py`, `checker_columns.py`, one-to-one Hungarian matching):
  - vs posted `223`: `86/223` (`rmsd = 0.1766`)
  - vs `data/tv_223.xyz`: `78/223` (`rmsd = 0.1888`)
  - vs `data/unsubmitted_same_author_mdz_223.xyz`: `179/223` (`rmsd = 0.0762`)
  - vs `data/public_same_author_231.xyz`: `169/223` (`rmsd = 0.0744`)
  - vs `data/public_same_author_246.xyz`: `210/223` (`rmsd = 0.0536`)
  - vs `data/unsubmitted_same_author_unpanelled_241`: `174/223` (`rmsd = 0.0644`)
  - vs `data/unsubmitted_same_author_unpanelled_249`: `190/223` (`rmsd = 0.0616`)

## 6. Comparison Against Claim Code (Run After Independent Checker)

- `code/check_independent.py object/mdz_223.xyz`:
  `N 223 E_as_given -593.9241448883 |g| 9.71e-10 E_relaxed -593.9241448883 |g| 9.71e-10 zero 6 neg 0 lambda7 5.9591 dmin 0.9988` (matches our independent checker).
- `code/check_independent.py` on posted `223` (`E_as_given -590.5182477602 |g| 9.97e-04 E_relaxed -590.5182477878 |g| 1.08e-05 zero 6 neg 0 lambda7 4.3118`) and `data/tv_223.xyz` (`E_as_given -590.7858464717 |g| 3.07e-13 zero 6 neg 0 lambda7 4.1994`) also agree with our independent results.
- `code/motif.py object/mdz_223.xyz`, `code/tile_id.py object/mdz_223.xyz`, `code/align_crystal.py object/mdz_223.xyz A15|sigma`, and `code/align_objects.py` (`210/223` vs `data/public_same_author_246.xyz`, `169/223` vs `data/public_same_author_231.xyz`, `85/223` vs `data/tv_223.xyz`) agree with our independent checks (all rigid overlap counts are lower bounds; `align_objects.py` uses deterministic central-triple seeding).

Note: `CLAIM.md` claims partial win `p1` (`N in 101..250` with structural motif) and explicitly notes Google Scholar was not searched. All numerical, structural, calibration, polish, Hessian, determinism, and margin claims in `CLAIM.md` and `REPRODUCE.md` reproduce cleanly.

pass: true
