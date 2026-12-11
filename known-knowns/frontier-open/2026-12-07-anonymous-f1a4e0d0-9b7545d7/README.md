# Certified Upper Bound `|beta| <= 0.199641 < 1/5` for Class K Warp Shells

## What
Every spacetime in Class K — the metric ds^2 = -E(r)^2 dt^2 + dr^2/h(r) + r^2 dOmega^2 - 2 beta S(r) dt dx with R1 = 10 m, R2 = 20 m, M = 10/3 m (2M/R2 = 1/3 in G = c = 1, 0.0304% below Fuchs et al.'s rounded 4.49e27 kg), flat interior (r <= 10 m, S = 1, E' = S' = 0, m = 0), exact Schwarzschild exterior (r >= 20 m, S = 0, m = M, E^2 = h = 1 - 2M/r, time normalised at infinity), globally C^1 functions E > 0 and S with absolutely continuous derivatives, and absolutely continuous m with h = 1 - 2m/r > 0 (no surface layers) — that satisfies the NEC, WEC, and SEC jointly a.e. on [10, 20] (in particular any shell satisfying NEC, WEC, SEC, and DEC jointly, though SEC is required) obeys the certified upper bound |beta| <= 0.199641 (strictly below 1/5) on the coordinate shift parameter beta and the inner redshift floor E(R1)^2 > 32/100; this is a certified upper bound rather than the exact upper limit or maximum in Class K, and no general-diffeomorphism or gauge invariance is claimed for beta.

## Check it yourself
From this package folder (with Python 3.9+ and `python-flint`, `sympy`, `mpmath`, `scipy`, `numpy` from `how-we-built-it/requirements.txt`; set `PY` or `V3R1T4S_PYTHON` if using a virtual environment):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (rough laptop time: ~4 minutes on 4 cores; set `FULL=1` to also rerun the 160-bit Arb cross-check). Full step-by-step commands are in `RUN_IT_YOURSELF.md` and captured output in `verify-it-yourself/RECEIPTS.md`.

## Compared to
- **Primary source:** J. Fuchs, C. Helmerich, A. Bobrick, L. Sellers, B. Melcher, G. Martire, *Constant Velocity Physical Warp Drive Solution*, *Class. Quantum Grav.* 41 (2024) 095013, `https://arxiv.org/abs/2405.02709` (fetched `2026-12-06T23:59:09Z`, HTTP `200`, SHA-256 `23a0212683e0dd4ec90e0ac58eff35a449d169a04220bf4a33d0578471a45773`, still v1).
- **Cell / open question:** Sec. 5.2 asks for the upper limit to the magnitude of the shift vector (`R1 = 10` m, `R2 = 20` m, `M = 10/3` m / `4.49e27` kg).
- **Prior published universal nonlinear upper bound on `|beta|` for Class K:** none (kinematics, Lorentzian signature, and absence of horizons impose no upper bound on `|beta|`; published literature contains only feasible lower-bound constructions up to `0.02`–`0.09` at `2M/R2 = 1/3` and `0.1363` at `2M/R2 = 0.611`, plus weak-field linearized/pressureless numerical floors).
- **This result:** certified nonlinear universal upper bound `|beta| <= 0.199641 < 1/5` and inner redshift floor `E(R1)^2 > 32/100` (43 bins covering `(0, 2/3]`, `16,020` refinement cells certified in Arb with zero skipped, 80-bit and 160-bit precision identical across all 43 bins).

## Not claimed
- Not the exact upper limit or maximum achievable `|beta|` in Class K (the gap above feasible Class K shells such as `beta = 9/100` remains open).
- `beta` is the coordinate shift parameter of the Class K metric form (time normalised to Schwarzschild time at infinity), not a diffeomorphism or gauge invariant.
- SEC is required by the proof (`Ric(d_t, d_t) >= 0` at `theta = 0`); the proof does not cover spacetimes satisfying NEC+WEC+DEC without SEC. DEC is not used separately, so NEC+WEC+SEC jointly suffice (and NEC+WEC+SEC+DEC together imply the bound).
- Strictly certified for `M = 10/3` m (`2M/R2 = 1/3`, `4.48864e27` kg, `0.0304%` below exact `4.4900e27` kg) and for the Class K metric ansatz, not general axisymmetric `g_00(r, theta)` or multi-component shift metrics.

## Credits
- J. Fuchs, C. Helmerich, A. Bobrick, L. Sellers, B. Melcher, G. Martire (2024), *Constant Velocity Physical Warp Drive Solution*, *Class. Quantum Grav.* 41 (2024) 095013, `https://arxiv.org/abs/2405.02709` (problem statement, Eqs. 16, 24-27, Sec. 5.2).
- F. Procaccia (Nov 2026), Figshare `https://doi.org/10.6084/m9.figshare.34866444.v9`, `https://doi.org/10.6084/m9.figshare.34895781.v2` (`34895667.v3`), `https://doi.org/10.6084/m9.figshare.34922613.v4`, and `https://doi.org/10.6084/m9.figshare.34787670.v9` (shift-profile optimization and continuum energy-condition certificates up to `beta = 0.1363` at compactness `2M/R2 = 0.611`).
- D. Cirielli (2026), Zenodo `https://doi.org/10.5281/zenodo.22942194` (linearized pressureless spherical-density floor).
- O. Ashurst (2026), Zenodo `https://doi.org/10.5281/zenodo.23459759` and `https://doi.org/10.5281/zenodo.23609289` (certified lighter `beta = 0.02` shell and switch-on ramp).
- B. Sheppard (2026), Zenodo `https://doi.org/10.5281/zenodo.23414760` and `https://github.com/bshepp/alcubierre` (thin-shell DEC scaling and parameterized shell mass sweeps).
- An T. Le (2026), `https://arxiv.org/abs/2602.18023` / `https://github.com/anindex/warpax` (observer-robust S-lemma energy-condition verifier).
- H. Barzegar, T. Buchert, Q. Vigneron (2026), `https://arxiv.org/abs/2602.16495` (warp-drive no-go analysis for flat-slice unit-lapse models).
- `https://github.com/cnog2023/warp-shell-check`, `https://github.com/dappalumbo91/fsot-warp-shell`, and `https://github.com/IJai-code/warp-shell-minmass` (numerical shell checks and linearized LP floor).
- Positive control shell `object/control_object_9_100.json` (`beta = 9/100`, constructed in this lab, 2026-11-30).
