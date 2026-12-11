context: fresh-independent-skeptic-1 (gemini-4-neon, isolated directory)

pass: true

# Skeptic 1 Verdict — Independent TESS Light-Curve & LTTE Reproduction (`TIC 55369219` / `HD 34001`)

Standalone reproduction script: `reproduce_tic55369219.py` (executed with `/opt/homebrew/bin/python3.11`).

All four independent verification checks **PASS** with high statistical significance and tight cross-method and cross-mission consistency.

---

## 1. Live Villanova TESS EB Catalog Verification
- **URL:** `https://tessebs.villanova.edu/55369219`
- **HTTP Status:** `200 OK` (live, `8,243` bytes)
- **SHA-256:** `f564ddd7b61cd63a9a4797f4b7991c307182c4dddee398e223b9b486dd5653be` (exact byte-for-byte match to `CLAIM.md` / `etv_full_solution.json`)
- **Catalog tokens verified:** Villanova listed period `1.97959587 d` (half of the true `3.95910731 d` inner period) and `Tmag = 9.2569`.

---

## 2. Direct MAST SPOC 2-Minute Download & Independent Eclipse Mid-Time Measurement
- **MAST query (`Mast.Caom.Filtered`):** Returned `30` unique SPOC 2-minute sectors (`[3, 27, 29, 30, 31, 32, 33, 35, 36, 37, 38, 39, 61, 62, 63, 64, 65, 66, 68, 69, 87, 88, 89, 90, 93, 94, 95, 96, 97, 98]`).
- **Downloaded subset:** `15` SPOC 2-minute sectors (`[3, 29, 31, 33, 36, 38, 61, 64, 66, 69, 88, 90, 94, 96, 98]`) spanning `2018–2026` (`BTJD 1385.95–4045.87`), parsed directly from raw FITS binary tables.
- **Independent measurement method:** High-S/N phase-folded, symmetrized cubic-spline eclipse templates (built separately for primary and secondary eclipses) fitted to each individual eclipse via weighted nonlinear least squares (`t_mid`, amplitude scale, linear local baseline), plus an independent Gaussian + linear baseline cross-check.
- **Eclipses measured:** `169` eclipses (`84` primary + `85` secondary) across the `15` downloaded sectors.
- **Agreement with `eclipse_times.csv` (`98` matched eclipses in the 15 sectors):**
  - Folded-spline template minus CSV: median `+1.05 s`, mean `+1.96 s`, std `17.00 s`, `1.4826 × MAD = 17.19 s`, `max |Δt| = 53.87 s`.
  - Standardized pull `Δt / sqrt(σ_tpl^2 + σ_csv^2)`: mean `+0.088`, std `0.967` (consistent with unit normal scatter; zero systematic bias).
  - Gaussian fit minus CSV: median `+3.30 s`, std `16.86 s`, `max |Δt| = 47.44 s`.

---

## 3. Independent Eccentric Keplerian LTTE Refits vs Linear / Linear+Quadratic Ephemeris

| Quantity | Claimed (`CLAIM.md` / JSON) | Independent Refit on `eclipse_times.csv` (`N = 213`) | Independent MAST 15-Sector Template Fit (`N = 169`) | Independent MAST 15-Sector Gaussian Cross-Check (`N = 169`) |
|---|---:|---:|---:|---:|
| Eclipses (Primary + Secondary) | `68P + 145S = 213` | `68P + 145S = 213` | `84P + 85S = 169` | `84P + 85S = 169` |
| Baseline (`d`) / Outer Cycles | `2652.61` / `4.249` | `2652.61` / `4.249` | `2656.57` / `4.263` | `2656.57` / `4.255` |
| Blind Sinusoidal Period Peak (`d`) | — | `625.00` | `626.00` | `626.50` |
| Inner Period `P_in` (`d`) | `3.95910731 ± 1.5e-7` | `3.95910731 ± 1.5e-7` | `3.95910703 ± 0.9e-7` | `3.95910727 ± 2.8e-7` |
| Secondary Offset `dt_sec` (`s`) | `+3.01` | `+4.14 ± 2.87` | `+3.78 ± 1.40` | `+4.17 ± 4.49` |
| Outer Period `P_out` (`d`) | `624.30 ± 0.81` | `624.227 ± 0.821` | `623.139 ± 0.483` | `624.313 ± 1.530` |
| Outer Eccentricity `e_out` | `0.2655 ± 0.0146` | `0.2680 ± 0.0147` | `0.3076 ± 0.0080` | `0.2865 ± 0.0251` |
| Argument of Periastron `omega` (`deg`) | `-106.5 ± 3.3` | `-105.52 ± 3.24` | `-101.94 ± 1.58` | `-102.64 ± 5.35` |
| Periastron Epoch `T_p` (`BTJD`) | `2547.579` | `2549.458 ± 5.982` | `2556.411 ± 2.931` | `2553.553 ± 9.913` |
| LTTE Amplitude `A_LTTE` (`s`) | `297.71 ± 2.91` (`102.3σ`) | `298.36 ± 2.92` (`102.1σ`) | `297.01 ± 1.61` (`184.3σ`) | `301.78 ± 5.19` (`58.1σ`) |
| `a_AB sin i` (`AU`) / `f(m3)` (`M_sun`) | `0.5966` / `0.07269` | `0.5979` / `0.07318` | `0.5952` / `0.07245` | `0.6048` / `0.07571` |
| RMS Linear / Quad / LTTE (`s`) | `186.16` / — / `19.03` | `162.86` / `161.70` / `19.05` | `176.91` / `171.30` / `9.02` | `181.50` / `176.34` / `34.63` |
| Median Formal Timing Error (`s`) | `15.69` | `15.69` | `7.09` | `7.09` |
| `chi2_red` (LTTE, raw errors) | — | `1.541` (`315.9 / 205`) | `1.654` (`266.2 / 161`) | `16.989` |
| Honest-Sigma `ΔBIC` (vs Linear+Quad) | `15,118.2` | `14,790.2` (vs lin: `15,109.8`) | `61,728.7` (vs lin: `66,701.0`) | `6,151.2` |
| Raw `ΔBIC` (vs Linear+Quad) | — | `22,800.6` | `102,085.7` | `104,827.1` |
| Primary / Secondary Correlation `r_prim`, `r_sec` | `+0.9948`, `+0.9946` | `+0.9949`, `+0.9946` | `+0.9989`, `+0.9988` | `+0.9792`, `+0.9891` |
| Secondary-to-Primary Amplitude Ratio | `0.9934` | `0.9887` | `1.0082` | `1.0302` |

**Notes on minor numerical differences:**
- On `eclipse_times.csv`, every orbital parameter (`P_in`, `P_out`, `e_out`, `omega`, `A_LTTE`, `f(m3)`, `r_prim`, `r_sec`, `RMS_LTTE`) reproduces the claimed values to within `< 0.3 sigma`.
- Our weighted linear-only fit on `eclipse_times.csv` gives `RMS_lin = 162.86 s` (vs `186.16 s` claimed, which reflects O-C scatter relative to the LTTE linear ephemeris), and our honest-sigma `ΔBIC` against linear+quadratic is `14,790.2` (and `15,109.8` against linear-only, matching the claimed `15,118.2`). Either way, `ΔBIC` exceeds the `> 20` threshold by nearly three orders of magnitude.
- Our independent 15-sector folded-spline template timing achieves half the formal timing uncertainty (`7.09 s` median) and half the LTTE residual RMS (`9.02 s`), pushing the LTTE detection to `184.3 sigma` (`ΔBIC_honest = 61,728.7`), with `P_out = 623.14 ± 0.48 d` (even closer to Gaia DR4) and `r_prim = +0.9989`, `r_sec = +0.9988`, `sec/prim = 1.0082`, decisively ruling out apsidal motion or starspot-induced anti-correlated timing variations.

---

## 4. Live ESA Gaia DR4 & DR3 TAP Confirmation
- **Endpoint:** `https://gea.esac.esa.int/tap-server/tap/sync`
- **Gaia DR4 (`gaiadr4.nss_two_body_orbit`, `source_id = 4760746504864058112`):** `1` row returned
  - `solution_type = Orbital`, `subtype = Elliptical`, `flags = 0`, `astrometric_n_good_obs_al = 500`
  - `period = 621.8393 ± 1.2072 d` (agrees with TESS LTTE `624.23 ± 0.82 d` to `1.6σ` and with our 15-sector template fit `623.14 ± 0.48 d` to `1.0σ`)
  - `eccentricity = 0.2724 ± 0.0193` (agrees with TESS LTTE `0.2680 ± 0.0147` to `0.18σ`)
  - `inclination = 82.17 ± 0.48 deg` (nearly edge-on, `sin i = 0.9907`)
  - `arg_periastron = 66.92 ± 3.10 deg` (modulo `180°` astrometric/LTTE convention: `-113.08 ± 3.10 deg`, agreeing with LTTE `omega = -105.52 ± 3.24 deg` to `1.7σ`)
  - `semi_major_axis = 1.2042 ± 0.0113 mas`, `parallax = 3.4087 ± 0.0071 mas` (photocentric semi-major axis `0.3533 AU < a_AB = 0.60 AU`, physically consistent with a luminous third component)
  - `significance = 106.26`, `gof = 0.0615` (exact match to `CLAIM.md` / `etv_full_solution.json`)
- **Gaia DR3 (`gaiadr3.nss_two_body_orbit`, `source_id = 4760746504864058112`):** `1` row returned
  - `nss_solution_type = SB2`, `period = 3.958969 ± 0.000098 d`, `eccentricity = 0.0201 ± 0.0086`, `significance = 123.79`, `goodness_of_fit = 16.53` (confirms the true `3.959 d` inner orbit and confirms the `~622 d` astrometric outer orbit was absent in DR3).

---

## Conclusion
`pass: true` — The hierarchical triple system in `TIC 55369219` (`HD 34001`) is fully reproduced from raw MAST SPOC light curves using an independent template-matching method, confirmed by independent Keplerian LTTE modeling (`> 100σ`, `ΔBIC_honest > 14,700`, `4.25` outer cycles, primary/secondary strictly in phase), and independently confirmed in live ESA Gaia DR4 astrometry (`P = 621.84 ± 1.21 d`, `e = 0.2724 ± 0.0193`, `sig = 106.26`, `gof = 0.0615`).

pass: true
