# Full-X0 Continuous-Time (V-b) Verification of ARCH-COMP AINNCS 2D Spacecraft Docking

## What

The 5-tier exact-rational interval certificate cert/manifest.json (sha256 654100f992fde2f0e7dc7e56063e9f7f725d929ef4bf75fad44a45ca55411efa, 1,739,318 unique 4D cells) satisfies full criterion (V-b) for target arch-comp-ainncs-docking-full-initial-set on the unmodified Kiguli/ARCH-COMP2026 Docking benchmark (commit d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26; model.onnx sha256 cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7), proving continuous-time property (14) sqrt(vx^2 + vy^2) <= 0.2 + 2*0.001027*sqrt(sx^2 + sy^2) for every initial state in X0 = [70, 106]^2 x [-0.28, 0.28]^2 and all t in [0, 40] s under 1 s zero-order hold with exact-real / float64-bounded controller semantics.

*(Note: inside this package, `cert/manifest.json` lives at `object/manifest.json` with identical SHA-256 `654100f992fde2f0e7dc7e56063e9f7f725d929ef4bf75fad44a45ca55411efa` and identical chunks `object/cells_00.csv.gz`–`object/cells_34.csv.gz`, 20.80 MB total.)*

## Check it yourself

From this package folder, with Python 3.9+ (`numpy`, `mpmath`):

```sh
sh verify-it-yourself/run_checks.sh
```

- **Expected last line:** `PASS` (exit status `0`)
- **Rough laptop time:** ~2.7 minutes wall (~0.048 CPU-hours) for standard asymmetric CROWN (`CROWN_METHOD=asymmetric`, default), or ~2.0 minutes wall (~0.036 CPU-hours) with `CROWN_METHOD=parallel` — more than 480x faster than the 24 CPU-hour budget.
- **Offline mode:** set `DOCKING_MODEL_ONNX` to a local copy of `model.onnx` (verified against SHA-256 `cc46c45e5ee7a0a5df433d31b19089cebe2ae64aeb6a0dc7ec47e51818368bf7`). Otherwise `run_checks.sh` downloads the pinned commit file once from `Kiguli/ARCH-COMP2026` and checks its SHA-256 before running.

## Compared to

- **Primary status table:** ARCH-COMP26 Category Report: Artificial Intelligence and Neural Network Control Systems (AINNCS) for Continuous and Hybrid Systems Plants (Sasaki et al., EPiC Series in Computing Vol. 110, pp. 85–130, published July 3, 2026, DOI `10.29007/637n`), `https://easychair.org/publications/paper/GsKW`, re-fetched `2026-12-10T02:50:21Z` (HTTP `200`, SHA-256 `6c42855dd27c0af6fc18b58a44428c8208bf7747ca6a63c068256786600b1382`; PDF SHA-256 `964326d7d418eeb9ecc258c655f358e1764fdb08fdc1d97e0a12432cc3c7fb3e`).
- **Benchmark cell:** 2D Spacecraft Docking, full initial box $X_0 = [70, 106]^2 \times [-0.28, 0.28]^2$, 1 s zero-order hold, continuous time $t \in [0, 40]\text{ s}$, unmodified `Kiguli/ARCH-COMP2026` commit `d55dcc39f6496720adbf8ffdb7ff8c6e04bb8f26`.
- **Published value:** Unsolved (`?`) across ARCH-COMP22 through ARCH-COMP26 — CORA `?` (`95.038 s`, Table 1 p. 101 / Sec. 4.1.10 p. 106), JuliaReach `?` (`7.489 s`, Table 4 p. 117 / Sec. 4.4.10 p. 121; largest prior sound result verifies only the inner 25% velocity sub-box $[70, 106]^2 \times [-0.14, 0.14]^2$), CROWN-Reach and immrax no result; Section 5 (printed p. 124): *"the nonlinear safety specification causes the benchmark to remain unsolved one more year."* Subsequent 2026 literature (`arXiv:2609.16298` CLIPPER, Sep 2026; `arXiv:2611.20781v2` ReachECO, Dec 3, 2026) likewise marks the unmodified ARCH-COMP `tanh` controller unverified (`×`).
- **Our certified result:** Full $X_0$ verified over continuous $t \in [0, 40]\text{ s}$ (`1,739,318` cells, global worst continuous-time bound $g(t \in [0, 40]) \le -0.00193039 < 0$, minimum `U_cert` CROWN slack `+1.266003e-04` asymmetric / `+1.265901e-04` parallel).

## Not claimed

- Not claiming analytical worst-case `float32` rounding bounds for `onnxruntime` beyond the exact-real / `float64`-bounded controller semantics specified verbatim in `(V-b)` (empirical `|u_ort_f32 - u_f64|` over 10,000 reachable states is `5.753e-07`, `220x` smaller than the minimum verified slack `+1.266e-04`, and `2.74e-07` vs `+1.282e-04` margin on the tightest cell, documented as a sanity check rather than an analytical float32 proof).
- Not claiming safety beyond $t = 40\text{ s}$ or for initial states outside $X_0 = [70, 106]^2 \times [-0.28, 0.28]^2$.
- Not claiming a `(V-a)` proof via CORA, JuliaReach, CROWN-Reach, POLAR-Express, or immrax, nor claiming that `1,739,318` cells is minimal.

## Credits

- **ARCH-COMP AINNCS organizers & Spacecraft Docking benchmark authors:** U. Ravaioli et al. (2022), D. M. Lopez et al. (ARCH-COMP22–25), S. Sasaki, B. Wooding, T. T. Johnson, M. Althoff, L. Benet, S. Coogan, M. Forets, A. Harapanahalli, L. Koller, T. Ladner, C. Schilling, H. Zhang, and X. Zhong (ARCH-COMP26 AINNCS Category Report, `https://easychair.org/publications/paper/GsKW`, benchmark repo `https://github.com/Kiguli/ARCH-COMP2026`).
- **Prior tools & baselines compared against:** JuliaReach (`ClosedLoopReachability.jl`), CORA, CROWN / `auto_LiRPA` (H. Zhang et al. 2018; K. Xu et al. 2020), `immrax`, POLAR / POLAR-Express, ReachMM (S. Jafarpour, A. Harapanahalli, S. Coogan, `arXiv:2307.14938`), GoTube v2.0, CLIPPER (O. Akinwande, M. Kochenderfer, C. Barrett, `arXiv:2609.16298`), and ReachECO (F. Kresse et al., `arXiv:2611.20781v2`).
- **Mathematical foundations & software libraries:** W. H. Clohessy & R. S. Wiltshire (1960), symbolic cell mapping / Conley-index finite abstraction (M. Dellnitz & O. Junge 2002; K. Mischaikow & M. Mrozek), NumPy, and `mpmath`.
- **Contributor credit:** `anonymous-f1a4e0d0` (V3R1T4S verification framework).
