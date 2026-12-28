# Prospective Preregistration — ccd-kob-andersen-crystal-ground-states

- **Date frozen**: 2026-12-28 (America/Denver)
- **Target slug**: `ccd-kob-andersen-crystal-ground-states` (`known-unknowns/packings-physics/ccd-kob-andersen-crystal-ground-states.md`)
- **Competing PRs check**: 0 PRs across all 1,565 V3R1T4S PRs (verified against `/workspace/v3r1t4s-hunt-dec28/scan/all_prs.json` and `claimmap.json`, downloaded 2026-12-28).

## Live Primary-Source Baselines (fetched 2026-12-28, HTTP 200)
- CCD index: `https://www-wales.ch.cam.ac.uk/CCD.html`
- `BLJ_60_prim.ascii` (`https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_60_prim.ascii`): 30-atom primitive cell (tiles to N=60, 48 A + 12 B), tabulated `-7.4903`, lattice sum `-7.490330`.
- `BLJ_256_prim.ascii` (`https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_256_prim.ascii`): 256-atom cell (205 A + 51 B), tabulated `-7.4281`, lattice sum `-7.428094`.
- `BLJ_320_prim.ascii` (`https://www-wales.ch.cam.ac.uk/~wales/CCD/NEW_BINARY_LJ_MINIMA/BLJ_320_prim.ascii`): 40-atom primitive cell (tiles to N=320, 256 A + 64 B), tabulated `-7.5015`, lattice sum `-7.501546`.

## Exact Potential & Objective
Kob-Andersen 80:20 binary Lennard-Jones with Stoddard-Ford quadratic smoothing at `rc = 2.5 * sigma_ab`:
- `sigma_AA = 1.0, sigma_AB = 0.8, sigma_BB = 0.88`
- `eps_AA = 1.0, eps_AB = 1.5, eps_BB = 0.5`
- For `0 < r < rc = 2.5 * sigma_ab`:
  `phi_ab(r) = 4 * eps_ab * [ (sigma_ab/r)^12 - (sigma_ab/r)^6 + (6*(sigma_ab/rc)^12 - 3*(sigma_ab/rc)^6)*(r/rc)^2 - (7*(sigma_ab/rc)^12 - 4*(sigma_ab/rc)^6) ]`
- `phi_ab(r) = 0` for `r >= rc`.
- Full periodic lattice sum over all integer image vectors `n in Z^3` with `|r_j + H*n - r_i| < rc` (never minimum-image).

## Acceptance Criteria
1. **Calibration**: Independent C and Python/mpmath evaluators reproduce all three hosted CCD baselines to within `1e-5` (target `< 1e-6`).
2. **Full Win**:
   - `N = 60` (exact 48 A + 12 B, or primitive divisor tiling to 48 A + 12 B) with relaxed zero-pressure `E/N <= E_CCD60 - 1e-4` (`<= -7.490430`), OR
   - `N = 320` (exact 256 A + 64 B, or primitive divisor tiling to 256 A + 64 B) with relaxed zero-pressure `E/N <= E_CCD320 - 1e-4` (`<= -7.501646`).
3. **Partial Win (p1)**:
   - Periodic cell with `321 <= N <= 5000` and exact `N_A = 4 * N_B` with relaxed zero-pressure `E/N <= -7.501546 - 1e-3` (`<= -7.502546`).
4. **Stationarity & Physical Validity**:
   - Residual Cartesian force norm `max_i |F_i| < 1e-8`
   - Residual Cauchy virial stress `max_{a,b} |sigma_{a,b}| < 1e-7`
   - Minimum pairwise interatomic distance `r_min > 0.5`
   - Exact IEEE-754 float64 and 30-digit `mpmath` agreement on `E/N` to `< 1e-11`.

## Independent Verification & Tightened Negative Controls
Two from-scratch verifiers (C float64 + Python `mpmath` 30-digit). Every negative control must be REJECTED:
- **NC1 (Coordinate perturbation)**: Displace atom 0 by `+0.2` -> fails force stationarity / raises energy.
- **NC2 (Wrong composition)**: Flip one A atom to B -> fails 4:1 composition check.
- **NC3 (Baseline non-improvement)**: Pass hosted CCD baseline -> fails strict record-beating margin.
- **NC4 (Overlapping atoms)**: Place atom 1 at `r_0 + (0.01, 0, 0)` -> fails `r_min > 0.5` and energy bound.
- **NC5 (Non-zero stress)**: Scale lattice matrix `H` by `1.02` -> fails `max|sigma| < 1e-7`.
