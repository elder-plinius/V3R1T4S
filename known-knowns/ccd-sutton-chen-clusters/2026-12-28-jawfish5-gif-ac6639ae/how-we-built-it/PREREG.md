# Prospective Preregistration: ccd-sutton-chen-clusters

- **Problem ID**: `ccd-sutton-chen-clusters` (Doye-Wales Cambridge Cluster Database Sutton-Chen metal clusters, `N <= 80`)
- **Date frozen (UTC)**: 2026-12-28T23:02:00Z
- **Workspace**: `/workspace/v3r1t4s-hunt-dec28/ccd-sutton-chen-clusters/`

## 1. Exact Potential Form and Parameters (CCD Reduced Units)
In reduced units (`eps = 1`, `a = 1`):
$$V(\mathbf{r}_1, \dots, \mathbf{r}_N) = \sum_{1 \le i < j \le N} r_{ij}^{-n} - c \sum_{i=1}^{N} \sqrt{\rho_i}, \qquad \rho_i = \sum_{j \ne i} r_{ij}^{-m}$$
with exact Doye-Wales (1998) / CCD `potential.html` parameters:
- **12-6 (Ag, Rh)**: `n = 12, m = 6, c = 144.41`
- **9-6 (Ni, Cu)**: `n = 9, m = 6, c = 39.432`
- **10-8 (Au, Pt)**: `n = 10, m = 8, c = 34.408`

## 2. Live Baseline Provenance
Fetched live on 2026-12-28 (UTC) from `https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/`:
- `SC.html` (HTTP 200), `SC/potential.html` (HTTP 200)
- `SC/12-6/table.12-6.html` (HTTP 200, 78 rows, `N = 3..80`) + `SC/12-6/points/all.tar` (HTTP 200)
- `SC/9-6/table.9-6.html` (HTTP 200, 78 rows, `N = 3..80`) + `SC/9-6/points/all.tar` (HTTP 200)
- `SC/10-8/table.10-8.html` (HTTP 200, 78 rows, `N = 3..80`) + `SC/10-8/points/all.tar` (HTTP 200)
- Literature check: GrowPAL 2024 (PMC11171261, HTTP 200) reports new minima at **12-6 N = 68** and **10-8 N = 58**; Shao-Liu-Cai 2005 reports 12-6 N = 68. Beating the CCD table alone at `(12-6, N=68)` or `(10-8, N=58)` is explicitly excluded as a win unless it also beats the GrowPAL 2024 / Shao-Liu-Cai 2005 published values by `>= 1e-3`.

## 3. Target Sizes and Search Plan
- **Calibration & p2 Audit**: Verify exact energy reproduction (`< 1e-4`) and re-polish all `3 x 78 = 234` posted CCD point files.
- **Primary Search Targets** (highest leverage: multi-funnel competition between decahedral, icosahedral, fcc, and close-packed/stacking-fault motifs, especially where 1998 unseeded hit rate was lowest):
  1. **10-8 (Au/Pt)**, `N = 45..80` (excluding `N = 58` unless beating GrowPAL), prioritizing non-magic `C_1 / C_s / C_2v` sizes (`N = 55..80`).
  2. **12-6 (Ag/Rh)** and **9-6 (Ni/Cu)**, `N = 56..80` (excluding `12-6 N = 68` unless beating GrowPAL).
- **Search Methods** (C + OpenMP L-BFGS, wall-clock capped at ~4.5 min total):
  - Cross-variant seeding: relax 12-6 and 9-6 posted minima into 10-8 (and vice versa) at the same `N`.
  - Neighbour growth/deconstruction seeding: atom addition to `N-1` minima (on surface/cavity/facet sites) and atom deletion from `N+1` minima (all `N+1` single-atom deletions), plus 2-atom add/delete and surface-atom relocations.
  - Basin-hopping with L-BFGS (angular/surface-focused moves + random shakes) from diverse seeds (CCD `N`, cross-variant `N`, `N-1+1`, `N+1-1`, and crystallographic Marks decahedra / fcc / hcp stacking-fault fragments).

## 4. Success Criterion (Win Condition)
A claim for `(variant, N)` with `N <= 80` is a **full win** if and only if:
1. Calibrated energy `E*` is strictly lower by at least `1e-3` (reduced units) than `min(E_CCD_table, E_CCD_repolished, E_published)`.
2. Structure is polished in `__float128` / `mpmath` to gradient norm `||grad||_inf < 1e-10` (and `||grad||_2 < 1e-10`).
3. Full `3N x 3N` double-precision Hessian has exactly 6 near-zero rigid-body modes (`|lambda| < 1e-6`) and **no negative eigenvalue** (all remaining `3N - 6` eigenvalues `> 1e-6`).
4. Distinct-basin check: re-polishing the posted CCD point file yields an energy at least `1e-3` higher than `E*`.
5. Independent Python verifier passes all positive checks and all negative controls.

## 5. Negative Controls
Independent verifier must REJECT:
1. Perturbed witness (random Gaussian displacement `sigma = 0.05`) -> fails gradient norm / energy check.
2. Wrong atom count (`N-1` or `N+1` coordinates) -> fails atom count check.
3. Overlapping atoms (two atoms within `r < 1e-3`) -> fails finite energy / minimum separation check.
4. Posted CCD baseline (raw and re-polished) -> fails strict improvement margin `>= 1e-3`.
