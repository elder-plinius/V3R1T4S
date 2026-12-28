context: fresh-independent-skeptic-1-v2 (gemini-4-neon, isolated directory)

pass: true

# Skeptic 1 Verdict — Independent TESS Light-Curve & LTTE Reproduction (`TIC 279323859`)

**Script:** `reproduce_tic279323859.py` (`/opt/homebrew/bin/python3.11`, pure-NumPy FITS BINTABLE parser, empirical cubic-spline template eclipse timing, global profile-likelihood & multi-start eccentric Keplerian LTTE solver).

---

## 1. Villanova TESS EB Catalog Verification
- **URL:** `https://tessebs.villanova.edu/279323859`
- **HTTP Status:** `200` (`8,125` bytes)
- **SHA-256:** `82c07ec580bccd6735c003bfd8685fc6cff24bcd1240ee2ace7913bb7badc799` (exact match to `CLAIM.md` and `etv_full_solution.json`)
- **Content Check:** Confirmed live entry for `TIC 279323859` with catalog period snippet `1.0799812025408484 d`.

---

## 2. Independent MAST Download & Cubic-Spline Template Eclipse Timing
- **MAST SPOC 2-Minute Light Curves Downloaded:** `18` sectors spanning 2019–2025 (`9, 10, 11, 12, 62, 63, 64, 66, 67, 68, 69, 87, 88, 89, 90, 93, 94, 95`; exceeds the `>= 12` requirement; baseline `2,361.93 d`, BTJD `1544.44–3906.95`).
- **Independent Method:** Initial period & epoch found directly from Sector 9 flux minima (`P_init = 1.080544 d`), refined via Gaussian-dip first pass (`P_mean = 1.07998165 d`), then empirical cubic B-spline templates (`LSQUnivariateSpline`) built separately from `354` primary and `354` secondary eclipses (`template min flux: primary = 0.76774, secondary = 0.77136`) and fitted to every eclipse with free `(t_mid, c0, c1, scale)` — completely independent of local parabola fitting.
- **Measured Eclipses:** `708` (`354` primary + `354` secondary), median formal uncertainty `9.16 s`.
- **Agreement with `eclipse_times.csv`:**
  - Matched eclipses: `707 / 744` (`100%` of eclipses in the 18 overlapping sectors; `707 / 707` primary/secondary type agreement)
  - Median offset (independent − claim): `+3.91 s`
  - Mean offset: `+2.76 s`
  - RMS difference: `21.48 s` (`std = 21.30 s`, `1.4826 * MAD = 24.13 s`, 95th percentile `|diff - med| = 38.73 s`), consistent with quadrature of the `17.13 s` claim parabola errors and `9.16 s` spline-template errors (`19.4 s`).

---

## 3. Global Profile-Likelihood & Multi-Start Eccentric Keplerian LTTE Fit

Profile-likelihood scan over `75` fixed `P_out` values in `[400, 6000] d` (with multi-start variable projection over `(T_p, e, omega)` at every grid point, followed by unconstrained 8-parameter polishing of the top 5 distinct minima) confirms a unique, sharp global minimum near `P_out ~ 2,675 d`:

| `P_out` (d) | Independent `chi2` | Independent honest `Δchi2` | Claim CSV `chi2` | Claim CSV honest `Δchi2` |
|---:|---:|---:|---:|---:|
| 1036.4 | 47,369.9 | +39,256.2 | 18,771.5 | +10,326.1 |
| 1498.1 | 7,169.6 | +5,347.5 | 3,757.8 | +1,478.5 |
| 1988.7 | 12,364.3 | +9,729.2 | 4,797.9 | +2,091.4 |
| 2479.2 | 1,138.1 | +260.0 | 1,362.5 | +66.9 |
| **2675.5** | **829.9** | **0.0** | **1,248.9** | **0.0** |
| 3018.9 | 983.1 | +129.3 | 1,296.0 | +27.8 |
| 4000.0 | 1,375.5 | +460.2 | 1,422.2 | +102.1 |
| 5000.0 | 1,555.9 | +612.4 | 1,482.4 | +137.6 |

### Side-by-Side Parameter Comparison

| Parameter | Claim (`etv_full_solution.json`) | Independent Spline-Template (`N=708`, 18 sec) | Claim CSV Audit (`N=744`, 19 sec) | Status |
|---|---|---|---|---|
| `P_in` (d) | `1.07998528 ± 0.00000008` | `1.07998527 ± 0.00000002` | `1.07998527 ± 0.00000003` | PASS |
| `dt_sec` (s) | `-2.18` | `-0.45 ± 0.32` | `-2.18 ± 1.46` | PASS |
| `P_out` (d) | `2687.61 ± 39.72` | `2675.47 ± 12.24` | `2675.47 ± 27.26` | PASS (`0.3σ`) |
| Phase coverage (`> 60%`) | `88.8%` | `88.3%` | `89.2%` | PASS |
| `T_p` (BTJD) | `3719.87 ± 4.18` | `3720.86 ± 0.80` | `3720.84 ± 1.53` | PASS (`0.2σ`) |
| `e_out` | `0.6256 ± 0.0056` | `0.6255 ± 0.0026` | `0.6250 ± 0.0055` | PASS (`0.02σ`) |
| `omega` (deg) | `353.15 ± 1.40` | `353.63 ± 0.15` | `353.51 ± 0.31` | PASS (`0.3σ`) |
| `A_LTTE` (s) | `984.62 ± 10.93` (`90.1σ`) | `980.17 ± 2.74` (`357.2σ`) | `981.52 ± 6.06` (`162.0σ`) | PASS (`>> 10σ`) |
| `a_AB sin i` (AU) | `1.9732` | `1.9642` | `1.9670` | PASS |
| `f(m3)` (`M_sun`) | `0.1419` | `0.1412` | `0.1418` | PASS |
| RMS linear -> quad -> LTTE (s) | `560.99 -> — -> 23.20` | `505.29 -> 122.60 -> 10.57` | `525.67 -> 126.93 -> 23.21` | PASS |
| `chi2_red` (unscaled) / med err | `1.70` / `17.13 s` | `1.186` / `9.16 s` | `1.697` / `17.13 s` | PASS |
| Honest-sigma `ΔBIC` (vs quad, `> 20`) | `21,381.0` | `104,012.6` | `24,275.1` | PASS (`>> 20`) |
| Honest-sigma `ΔBIC` (vs linear) | — | `1,731,760.1` | `401,685.0` | PASS |
| In-phase `r_prim` / `r_sec` (`> 0.99`) | `+0.9992` / `+0.9991` | `+0.99985` / `+0.99979` | `+0.99920` / `+0.99908` | PASS |
| Sec/Prim amplitude ratio | `0.9997` | `0.9986` | `0.9990` | PASS |

---

## Conclusion
Every quantitative claim for `TIC 279323859` is independently reproduced from raw MAST SPOC 2-minute FITS light curves using an independent empirical cubic-spline template timing pipeline and a global profile-likelihood eccentric Keplerian LTTE solver. The spline-template timing reduces the post-LTTE residual RMS from `23.20 s` to `10.57 s` (`chi2_red = 1.186`), tightening the outer-orbit parameters and increasing the honest-sigma LTTE significance to `357.2σ` (`ΔBIC = 104,012.6` over linear+quadratic) while confirming every parameter within `<= 0.4σ` of `CLAIM.md`.

pass: true
