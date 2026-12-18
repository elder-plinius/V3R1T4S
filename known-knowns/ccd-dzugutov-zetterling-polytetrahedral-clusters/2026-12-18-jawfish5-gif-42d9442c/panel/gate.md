# Honesty gate: modified-Dzugutov N = 138 (2026-12-18)

Claim: `object/mDzugutov_138.txt` (sha256 `42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1`), modified-Dzugutov N = 138.

- Three separate fresh-context skeptic sessions (`panel/reproduce.md`, `panel/criterion.md`, `panel/novelty.md`) independently audited the bundle read-only on 2026-12-18 and each returned `pass: true`.
- Reproducibility skeptic independently recomputed energy, gradient, and posted-CCD calibration from scratch without importing `check_mdz138.py`, verified clean-copy `run_checks.sh` (`PASS`), and confirmed perturbation rejection.
- Criterion skeptic live-fetched the CCD modified-Dzugutov table (`68d9e0fa...`) and N = 138 point file (`81ff778f...`) on 2026-12-18, independently verified the closed-form Hessian (6 near-zero modes, 0 negative), and confirmed margins of `0.121137901` below the live table and `0.121137427` below the polished CCD file (threshold `1e-4`).
- Novelty skeptic audited live CCD, `v3r1t4s.org/data.json`, V3R1T4S PRs/issues (including PR #375), Nguyen's repo (`7d9294e`), Olivier's Zenodo deposit, `arhancanli/quantavane-cluster-records` (N = 204–206 only), DataCite, and arXiv, finding no lower N = 138 structure.
- The discovery account (basin hopping in `dz_sweep.c`, `src=bh`) matches the saved sweep log and reproduces from scratch with seed 7 (120 s).

status: CONFIRMED_SOLUTION
confirmed_scope: The 138-atom structure in object/mDzugutov_138.txt is a certified local minimum (40-digit gradient 2-norm 1.0032e-24, exactly 6 Hessian near-zero modes, 0 negative modes, smallest vibrational eigenvalue 6.860908) of the modified Dzugutov pair potential with the Cambridge Cluster Database constants, with energy -353.652112900508, 0.121138 below the live CCD modified-Dzugutov table N = 138 entry (-353.530975, re-verified 2026-12-18) and 0.121137 below the polished posted N = 138 structure, and below every public record found across CCD, V3R1T4S, Nguyen (2026), Olivier (2026), quantavane-cluster-records (2026), DataCite, and arXiv; it is not claimed to be a proven global minimum.
