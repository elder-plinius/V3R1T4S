context: fresh-independent-skeptic-2 (gemini-4-carbon, isolated directory)

pass: true

# Skeptic 2 Independent Audit Verdict — `TIC 55369219` (`HD 34001`)
- **Target:** `tess-eb-etv-new-hierarchical-triple`
- **System:** `TIC 55369219` = `HD 34001` = `Gaia DR3/DR4 4760746504864058112` (`RA = 77.50849 deg`, `Dec = -61.59972 deg`)
- **Standalone Audit Script:** `audit_physics_blend_traps.py` (`/opt/homebrew/bin/python3.11`, verified runtime `25.78 s`)

## Summary Verdict
**PASS (`pass: true`).** Every physics, systematics, alias, dynamical stability, and blend/centroid trap has been independently audited from `eclipse_times.csv` (`213` eclipses: `68` primary, `145` secondary across `30` TESS sectors spanning `2,652.61 d`) and live ESA Gaia DR3 + DR4 TAP queries. All claimed parameters are reproduced within `< 0.3 sigma`, every false-positive mechanism (apsidal motion, starspot phase jitter, sector/cadence jumps, red noise, 1-year seasonal aliasing, and background/nearby eclipsing-binary blending) is quantitatively ruled out, and the TESS LTTE solution closes self-consistently in 3D mass/luminosity/orbit space with both the on-target Gaia DR3 RVS `SB2` inner orbit (`P_in = 3.95897 d`) and the on-target Gaia DR4 astrometric `Orbital` outer solution (`P_out = 621.84 d`).

---

## 1. In-Phase Primary vs. Secondary ETV Audit (Apsidal Motion & Starspots)

Independent weighted non-linear Keplerian LTTE fits (`Irwin 1952` exact eccentric delay) were executed separately on the joint dataset, primary eclipses alone, and secondary eclipses alone:

| Dataset | `N` | `P_out` (d) | `e_out` | `omega_AB` (deg) | `A_LTTE` (s) | Post-fit RMS (s) |
|---|---:|---:|---:|---:|---:|---:|
| **Joint (8-param, free `dt_sec`)** | 213 | `624.228 ± 0.821` | `0.2680 ± 0.0147` | `-105.52 ± 3.23` | `298.36 ± 2.92` | `19.05` |
| **Joint (7-param, `dt_sec = 0`)** | 213 | `624.268 ± 0.822` | `0.2686 ± 0.0147` | `-105.83 ± 3.23` | `298.28 ± 2.93` | `19.09` |
| **Primary eclipses only** | 68 | `623.107 ± 1.354` | `0.3105 ± 0.0286` | `-93.72 ± 5.23` | `295.87 ± 5.02` | `17.45` |
| **Secondary eclipses only** | 145 | `625.044 ± 1.030` | `0.2584 ± 0.0166` | `-111.97 ± 4.01` | `300.16 ± 3.60` | `18.73` |
| **Claimed (`CLAIM.md`)** | 213 | `624.30 ± 0.81` | `0.2655 ± 0.0146` | `-106.5 ± 3.3` | `297.71 ± 2.91` | `19.03` |

- **Exact phase & amplitude agreement (`ratio ~ 1.0`):**
  - Separate primary and secondary outer periods agree within `1.14 sigma` (`Delta P_out = +1.94 ± 1.70 d`).
  - Independent-fit secondary-to-primary amplitude ratio: **`A_sec / A_prim = 1.0145 ± 0.0211`**.
  - Joint-template projection amplitude ratio: **`A_sec / A_prim = 0.9836 ± 0.0152`**.
  - Waveform Pearson correlations: **`r_prim = +0.99487`**, **`r_sec = +0.99461`** (matching claimed `+0.9948` and `+0.9946`).
- **Apsidal motion ruled out:**
  - Joint constant secondary phase offset is `dt_sec = +4.14 ± 2.87 s`, corresponding to inner `e_in cos(omega_in) = (+1.9 ± 1.3) x 10^-5` (virtually circular inner binary).
  - Across `N_pairs = 80` directly paired primary and secondary eclipses within `±0.5` inner cycle (`|E_sec - E_prim| = 0.5`), the mean offset is `T_sec - T_prim - P_in/2 = +4.12 ± 3.30 s`, the secular apsidal drift rate is **`d(T_sec - T_prim)/dt = +3.096 ± 1.771 s/yr`** (`1.75 sigma`, statistically zero), and the anti-correlated `624.2 d` difference amplitude in `(T_sec - T_prim)` is **`-4.83 ± 5.19 s`** (`0.93 sigma`, `< 1.7%` of `A_LTTE`). Apsidal motion (`ratio = -1.0`) is rejected at `> 57 sigma`.
- **Starspot jitter ruled out:**
  - Primary and secondary fractional eclipse depths are nearly equal and invariant across all `30` sectors (`depth_prim = 0.03068 ± 0.00051`, `depth_sec = 0.03108 ± 0.00071`; `< 2.3%` relative depth scatter over `7.26 yr`), and starspot distortions cannot produce a `596.7 s` peak-to-peak strictly in-phase Keplerian signal with `19.05 s` white-noise residuals.

---

## 2. Sector/Cadence Systematics, Red-Noise, 1-Year Alias & Dynamical Physics Audit

- **Model preference & residual noise floor:**
  - Post-fit residual `RMS = 19.05 s` (`chi2_red = 1.541`, i.e., `1.24x` the median formal eclipse timing uncertainty of `15.69 s`), collapsing from `215.71 s` (LTTE-debiased linear ephemeris O-C RMS; `162.86 s` free weighted linear RMS; `161.70 s` free weighted quadratic RMS).
  - Using honest rescaled uncertainties (`chi2_red = 1.0` for the Keplerian model), **`ΔBIC = 15,109.8`** over linear and **`ΔBIC = 14,790.2`** over linear+quadratic (`ΔBIC = 15,059.4` and `14,722.7` in the 7-parameter `dt_sec = 0` parameterization), exceeding the `ΔBIC > 20` threshold by nearly three orders of magnitude.
- **TESS cycle/cadence-era & sector-offset systematics ruled out:**
  - Weighted-mean post-LTTE residuals across all four TESS mission cycles (spanning different SPOC/FFI cadence eras from 2018 to 2025) show zero step offsets (`< 0.8 sigma` everywhere):
    - **Cycle 1 (`S3`, `N = 5`):** `+1.86 ± 8.39 s` (`RMS = 19.80 s`)
    - **Cycle 3 (`S27–39`, `N = 76`):** `+0.59 ± 2.26 s` (`RMS = 18.52 s`)
    - **Cycle 5 (`S61–69`, `N = 60`):** `-1.91 ± 2.45 s` (`RMS = 19.38 s`)
    - **Cycle 7 (`S87–98`, `N = 72`):** `+0.87 ± 2.22 s` (`RMS = 19.26 s`)
  - Sector-averaged post-LTTE residuals across all `30` sectors have **`RMS = 7.47 s`** and **`chi2_red = 0.93`** (averaging down as `1/sqrt(N)` uncorrelated noise).
  - Time-ordered post-LTTE residual **lag-1 autocorrelation is `r_1 = -0.0774`** and **Durbin-Watson `DW = 2.147`**, confirming pure white noise with zero red-noise memory.
  - Across `28` individual sectors (`>= 5` eclipses, `> 10 d` span), the observed *intra-sector* ETV slope `d(O-C)/dt` correlates with the instantaneous Keplerian LTTE derivative at **`r = +0.9393`**, proving smooth continuous orbital acceleration *within* fixed-pointing 27-day sectors rather than sector-to-sector jumps.
- **1-year seasonal alias ruled out (`4.249` cycles in TESS Southern CVZ):**
  - `HD 34001` lies at **ecliptic latitude `beta = -82.65 deg`** (`7.35 deg` from the South Ecliptic Pole, inside the TESS Southern Continuous Viewing Zone), providing ~300–375 day continuous multi-sector stretches in Cycles 3, 5, and 7 (`4.249` full `624.23 d` cycles over `2,652.61 d`).
  - Sampling window power at `1 yr` is negligible (`|W(1/yr)|^2 = 0.0044`), and the generalized Lomb-Scargle global peak sits cleanly at `625.03 d`.
  - Forcing Keplerian fits at `1 yr`, `2 yr`, or the 1-year beat aliases `(1/365.25 ± 1/624.23)^-1` is decisively rejected:
    - `P = 365.25 d` (`1 yr`): `RMS = 117.73 s`, `Δchi^2_honest = +7,667.2`
    - `P = 730.50 d` (`2 yr`): `RMS = 151.22 s`, `Δchi^2_honest = +13,176.9`
    - `P = 230.44 d` (`1/yr + 1/P_out`): `RMS = 152.68 s`, `Δchi^2_honest = +13,426.3`
    - `P = 880.36 d` (`1/yr - 1/P_out`): `RMS = 157.66 s`, `Δchi^2_honest = +14,103.0`
- **Dynamical stability & 3-way physical closure (TESS ETV + Gaia DR3 SB2 + Gaia DR4 Astrometry):**
  - **Mardling-Aarseth stability:** `P_out / P_in = 624.228 / 3.9591073 = 157.67` (`>> 5`). Using the exact Mardling & Aarseth (2001) coplanar stability criterion at `e_out = 0.268` and `q_out = 0.5`, the critical ratio is `(P_out / P_in)_crit = 9.87`; `HD 34001` exceeds the dynamical stability limit by a factor of **`16.0x`**.
  - **Outer mass function & LTTE dominance:** `a_AB sin(i_out) = 0.5979 ± 0.0059 AU` and **`f(m_3) = 0.07318 ± 0.00216 M_sun`** (7-param `0.0731 M_sun`, claimed `0.0727 M_sun`). At `P_out / P_in = 157.7`, LTTE dominates (`A_LTTE = 298.4 s`), with a small (`~15%`, `A_dyn ~ 44.1 s`) coplanar Borkovits quadrupolar dynamical ETV contribution at the exact same period `P_out` that naturally accounts for the `+6.5 deg` shift between the astrometric line of apsides (`omega_phot - 180 deg = -113.08 ± 3.10 deg`) and the pure-LTTE ETV `omega` (`-105.83 ± 3.23 deg`).
  - **Exact 3-way mass & photocenter closure:**
    - Gaia DR3 `SB2` (`K_1 = 97.426 ± 0.787 km/s`, `K_2 = 83.160 ± 0.773 km/s`, `P_in = 3.958969 d`, `e_in = 0.0201`) yields `M_1 sin^3(i_in) = 1.1118 M_sun`, `M_2 sin^3(i_in) = 1.3025 M_sun` (`M_AB sin^3(i_in) = 2.4143 M_sun`), giving a strict minimum tertiary mass `m_3,min = 0.9367 M_sun`.
    - Live Gaia DR4 `Orbital` astrometry measures `i_out = 82.17 ± 0.48 deg` (matching the grazing `~3.1%`-depth inner EB geometry), `parallax = 3.4087 ± 0.0071 mas` (`d = 293.37 pc`), and photocenter semi-major axis `a_0 = 1.2042 ± 0.0113 mas = 0.3533 AU`.
    - For a coplanar triple (`i_in ~ i_out = 82.17 deg`), the true component masses are **`M_1 = 1.143 M_sun`**, **`M_2 = 1.340 M_sun`** (`M_AB = 2.483 M_sun`), and **`m_3 = 0.963 M_sun`** (`beta_M = m_3 / M_ABC = 0.2795`), with true inner-pair barycentric semi-major axis `a_AB = 0.6035 AU`.
    - Comparing `a_0 = 0.3533 AU` against `a_AB = 0.6035 AU` via `a_0 / a_AB = 1 - beta_L / beta_M` yields a third-light fraction **`beta_L = L_3 / L_tot = 0.1159`** (`11.6%`). Multiplying by the Gaia FLAME system luminosity (`L_tot = 9.114 L_sun`, `T_eff = 6598 K`) gives **`L_3 = 1.06 L_sun`** — the exact main-sequence luminosity of a **`0.96 M_sun` solar-type G-dwarf**!
    - Propagating the Gaia DR4 periastron epoch (`J2017.5 - 236.63 ± 5.42 d = BTJD 700.24`) forward by `3` outer cycles gives `BTJD 2565.76 ± 6.5`, phase-locked with the TESS ETV periastron epoch `BTJD 2548.81`.

---

## 3. Blend / Background EB & On-Target Gaia DR3/DR4 Confirmation

Live query of **`gaiadr4.gaia_source`** within **`60 arcsec`** (`~3` TESS pixels) of `(RA = 77.50849, Dec = -61.59972)` returned **6 sources total** (the target plus 5 ultra-faint background stars):

| `source_id` | Separation (`"`) | `G` (mag) | `G_RP` (mag) | Parallax (mas) | `F_RP / F_target` |
|---|---:|---:|---:|---:|---:|
| **`4760746504864058112` (`HD 34001`)** | **`0.16"`** | **`9.556`** | **`9.210`** | **`3.4087 ± 0.0071`** | **`1.000000`** |
| `4760746504862752640` | `22.41"` | `19.394` | `18.796` | `0.1152` | `0.000146` |
| `4760746706726418432` | `39.61"` | `20.266` | `19.111` | `0.8637` | `0.000110` |
| `4760746470504320256` | `41.71"` | `17.266` | `16.668` | `0.1321` | `0.001040` |
| `4760746711022949376` | `48.66"` | `19.300` | `18.427` | `0.8081` | `0.000206` |
| `4760746672367220096` | `52.22"` | `20.526` | `20.275` | `0.1846` | `0.000038` |

- **Background/blend EB physically impossible by `> 20x`:**
  - Within `21"` (`1` TESS pixel), neighbor contamination is **`0.0000%`** (`0` neighbors).
  - Within `60"` (`~3` TESS pixels), the brightest neighbor (`4760746470504320256` at `41.71"`) is `7.46 mag` fainter in `G_RP` (`G = 17.266`, `RP = 16.668`), and the **combined `G_RP` flux of all 5 neighbors within `60"` is `0.1539%`** of `HD 34001`. Even a 100%-total eclipse on every neighbor simultaneously could produce at most a **`0.1537%`** diluted depth — **`20.1x` shallower** than the observed **`3.096%`** TESS eclipse depth.
- **Direct sub-arcsecond Gaia DR3 & DR4 on-target proof:**
  - Querying `gaiadr3.nss_two_body_orbit`, `gaiadr4.nss_two_body_orbit`, and `gaiadr3.vari_eclipsing_binary` across all 6 sources within `60"` confirms that **every single detection belongs exclusively to `HD 34001` (`source_id = 4760746504864058112`)** and none of the 5 neighbors have any NSS or EB entry:
    1. **`gaiadr3.vari_eclipsing_binary`** (`solution_id = 375316653866487564`): confirms the eclipsing binary directly on `4760746504864058112` at `0.1"` Gaia spatial resolution.
    2. **`gaiadr3.nss_two_body_orbit`** (`solution_id = 4338096422163308546`): **`nss_solution_type = 'SB2'`** on `4760746504864058112` with **`P_in = 3.958969 ± 0.000098 d`**, `e_in = 0.0201 ± 0.0086`, `K_1 = 97.43 ± 0.79 km/s`, `K_2 = 83.16 ± 0.77 km/s`, `significance = 123.79` (the `-12.0 s` difference from TESS `P_in = 3.9591073 d` even matches the expected `v_z,AB / c ~ 11.9 s` outer-orbit Doppler shift during the Gaia DR3 RVS window).
    3. **`gaiadr4.nss_two_body_orbit`** (`solution_id = 4329405996008423489`): **`solution_type = 'Orbital'`** (`subtype = 'Elliptical'`) on `4760746504864058112` with **`P_out = 621.839 ± 1.207 d`** (`1.64 sigma` from TESS `624.23 ± 0.82 d`), **`e_out = 0.2724 ± 0.0193`** (`0.18 sigma` from TESS `0.2680 ± 0.0147`), `i_out = 82.17 ± 0.48 deg`, `a_0 = 1.2042 ± 0.0113 mas`, **`significance = 106.26`**, **`gof = 0.0615`**, and **`tuwe = 0.987`**.

`TIC 55369219` (`HD 34001`) is unreservedly confirmed as an on-target, dynamically stable, coplanar hierarchical eclipsing triple (`(F+F) + G`, `P_in = 3.95911 d`, `P_out = 624.23 d`).

pass: true
