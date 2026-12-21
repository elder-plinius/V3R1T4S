context: fresh-independent-skeptic-2-v2 (gemini-4-carbon, isolated directory)

pass: true

# Skeptic 2 Independent Physics, Blend & Trap Audit — `TIC 279323859` (`tess-eb-etv-new-hierarchical-triple`)

Independent standalone audit executed via `/opt/homebrew/bin/python3.11 audit_skeptic2.py` (runtime `27.30 s`), reading only local `CLAIM.md`, `eclipse_times.csv`, and `etv_full_solution.json`, plus live ESA Gaia DR4 TAP queries (`https://gea.esac.esa.int/tap-server/tap/sync`).

---

## 1. Joint & Separate Primary vs. Secondary Keplerian LTTE Audit (`eclipse_times.csv`)

### 1A. Dataset & Joint Keplerian LTTE Fit Verification
- **Dataset verified:** `744` eclipse mid-times (`371` primary, `373` secondary) across `19` TESS SPOC sectors (`S9–12, S62–64, S66–69, S87–90, S93–96`), spanning `1544.89975` to `3932.74553 BTJD` (`2387.85 d` baseline = `88.86%` of `P_out`, directly covering the sharp periastron passage in `S88–S89` around `BTJD ~ 3720`).
- **Independent weighted 8-parameter joint Keplerian LTTE fit** (uncertainties scaled by $\sqrt{\chi^2_{\rm red}} = 1.3026$):
  - $T_0 = 1544.88982366 \pm 0.00025289\text{ BTJD}$ (claimed: `1544.88982178 BTJD`)
  - $P_{\rm in} = 1.0799852829 \pm 0.0000000823\text{ d}$ (claimed: `1.07998528 ± 0.00000008 d`)
  - $\Delta t_{\rm sec} = -2.179 \pm 1.626\text{ s}$ (claimed: `-2.18 s`)
  - $P_{\rm out} = 2687.21 \pm 39.70\text{ d}$ (claimed: `2687.61 ± 39.72 d`; uniform-weight check: `2690.00 ± 41.43 d`)
  - $T_p = 3719.91 \pm 4.18\text{ BTJD}$ (claimed: `3719.87 ± 4.18 BTJD`)
  - $e_{\rm out} = 0.6256 \pm 0.0056$ (claimed: `0.6256 ± 0.0056`)
  - $\omega = 353.16^\circ \pm 1.40^\circ$ in $+z/c$ convention, equivalent to $\omega_{\rm AB} = 173.16^\circ \pm 1.40^\circ$ in Irwin `(-z/c)` convention (claimed: `353.15 ± 1.40 deg`)
  - $A_{\rm LTTE} \equiv a_{AB}\sin i_{\rm out}/c = 984.52 \pm 10.92\text{ s}$ (`90.1 sigma` scaled; unscaled formal error `8.39 s`, `117.4 sigma`; claimed: `984.62 ± 10.93 s`, `90.1 sigma`). Note: Irwin waveform half peak-to-peak semi-amplitude is $K_{\rm LTTE} = A_{\rm LTTE}\sqrt{1 - e_{\rm out}^2\cos^2\omega} = 771.58\text{ s}$ (full peak-to-peak ETV swing `1543.16 s = 25.72 min`), and $a_{AB}\sin i_{\rm out}$ / $f(M_3)$ in `CLAIM.md` are consistently derived from $a_{AB}\sin i_{\rm out}/c = 984.6\text{ s}$ with no convention mismatch.
  - **Model preference:** Residual RMS drops from `525.67 s` (best-fit 3-param linear; `565.49 s` wrt the LTTE inner linear ephemeris) and `126.93 s` (4-param quadratic) down to **`23.21 s`** (Keplerian LTTE). Honest-sigma ($\chi^2_{\rm red} = 1.0$) $\Delta\text{BIC} = 24,277.7$ (scaled formal errors) and `21,160.9` (uniform weights; claimed `21,381.0`) over linear+quadratic ephemeris (`>> 20`), and Gaussian MLE $\Delta\text{BIC} = 2,502.0$.

### 1B. Separate Primary vs. Secondary Keplerian LTTE Fits
- **Completely independent 7-parameter free Keplerian fits** (`T0, P_in, P_out, T_p, e_out, omega, A_LTTE` all free on each subset):
  - **Primaries only (`N = 371`):** $P_{\rm out} = 2737.21 \pm 63.86\text{ d}$, $T_p = 3717.05 \pm 6.04\text{ BTJD}$, $e_{\rm out} = 0.6294 \pm 0.0081$, $\omega(-z) = 171.53^\circ \pm 2.02^\circ$ (`+z`: `351.53°`), $A_{\rm prim} = 1003.89 \pm 17.28\text{ s}$, $\text{RMS} = 22.21\text{ s}$, $\chi^2_{\rm red} = 1.602$.
  - **Secondaries only (`N = 373`):** $P_{\rm out} = 2643.11 \pm 49.09\text{ d}$, $T_p = 3722.74 \pm 5.74\text{ BTJD}$, $e_{\rm out} = 0.6220 \pm 0.0078$, $\omega(-z) = 174.77^\circ \pm 1.93^\circ$ (`+z`: `354.77°`), $A_{\rm sec} = 966.36 \pm 13.80\text{ s}$, $\text{RMS} = 23.78\text{ s}$, $\chi^2_{\rm red} = 1.753$.
  - **Agreement across all free orbital parameters:** $\Delta T_p = +5.70 \pm 8.33\text{ d}$ (`0.68 sigma`), $\Delta\omega = +3.23^\circ \pm 2.80^\circ$ (`1.15 sigma`), $\Delta e = -0.0074 \pm 0.0112$ (`0.66 sigma`), free-fit amplitude ratio $A_{\rm sec}/A_{\rm prim} = 0.9626 \pm 0.0215$ (`1.74 sigma` from `1.000`, driven purely by the $P_{\rm out}$–$A_{\rm LTTE}$ covariance over `88.9%` cycle coverage).
- **Separate primary vs. secondary fits at the global-minimum orbit shape (`P_out = 2687.21 d`, `T_p = 3719.91`, `e_out = 0.6256`, `omega = 353.16°`):**
  - Free `(T0, P_in, A_LTTE)` per eclipse type: $A_{\rm prim} = 985.15 \pm 2.16\text{ s}$, $A_{\rm sec} = 983.91 \pm 2.23\text{ s}$ $\implies$ **`A_sec / A_prim = 0.9987 ± 0.0031`** (`0.42 sigma` from `1.0000`; fixed-ephemeris O-C ratio `0.9986`; claimed `0.9997`).
  - **In-phase correlation:** **`r_prim = +0.999204`**, **`r_sec = +0.999080`** (claimed: `+0.9992`, `+0.9991`).

### 1C. Apsidal Motion & Starspot Trap Check
- Across `347` paired same-cycle primary+secondary eclipses, the LTTE-corrected secondary-minus-primary offset $(t_{\rm sec} - t_{\rm prim} - 0.5 P_{\rm in})$ has mean `-1.25 ± 1.75 s` (joint fit `-2.18 ± 1.63 s`), corresponding to $e_{\rm in}\cos\omega_{\rm in} = -0.000037$ (circularized `1.08 d` inner binary).
- **Linear apsidal drift slope:** $d(t_{\rm sec} - t_{\rm prim})/dt = +0.510 \pm 0.780\text{ s yr}^{-1}$ (**`0.65 sigma`**, consistent with zero).
- Paired difference RMS is `33.08 s`, matching $\sqrt{2} \times 23.21\text{ s} = 32.82\text{ s}$ for uncorrelated white timing noise between primaries and secondaries. Anti-correlated apsidal motion and starspot O-C mimicking (Applegate/spot-transit asymmetries) are decisively ruled out.

---

## 2. Physical Plausibility, Dynamical Stability & Error Budget Audit

- **Projected inner-pair semi-major axis & mass function:**
  - $a_{AB}\sin i_{\rm out} = 1.9730 \pm 0.0219\text{ AU}$ (claimed: `1.9732 AU`).
  - $f(M_3) = \frac{4\pi^2 (a_{AB}\sin i_{\rm out})^3}{G P_{\rm out}^2} = 0.1419 \pm 0.0063\,M_\odot$ (claimed: `0.1419 M_sun`).
- **Inner & outer mass estimates (anchored by Gaia DR4):**
  - Gaia DR4 reports $T_{\rm eff} = 6776\text{ K}$, $G = 11.744\text{ mag}$, $G_{\rm BP} - G_{\rm RP} = 0.607\text{ mag}$, and $\varpi = 1.1868 \pm 0.0230\text{ mas}$ ($d \approx 842.6\text{ pc}$, unextincted $M_G \approx +2.12\text{ mag}$), characteristic of a detached F2V+F3V main-sequence eclipsing binary with nearly equal depths (`11.22%` primary vs `11.06%` secondary) and total inner mass $M_{AB} = M_1 + M_2 \approx 2.4\text{–}2.8\,M_\odot$.
  - Solving $M_3^3 \sin^3 i_{\rm out} / (M_{AB} + M_3)^2 = 0.1419\,M_\odot$:
    - For $M_{AB} = 2.0\,M_\odot$: $M_{3,\min} (i_{\rm out}=90^\circ) = 1.112\,M_\odot$; $M_3(60^\circ) = 1.348\,M_\odot$; $M_3(45^\circ) = 1.794\,M_\odot$.
    - For $M_{AB} = 2.4\,M_\odot$: $M_{3,\min} (i_{\rm out}=90^\circ) = 1.233\,M_\odot$; $M_3(60^\circ) = 1.490\,M_\odot$; $M_3(45^\circ) = 1.972\,M_\odot$.
    - For $M_{AB} = 3.0\,M_\odot$: $M_{3,\min} (i_{\rm out}=90^\circ) = 1.401\,M_\odot$; $M_3(60^\circ) = 1.687\,M_\odot$.
  - Thus the tertiary is physically well-behaved: a late-F/early-G single main-sequence star (contributing ~10–25% of optical flux, naturally consistent with the ~18% intrinsic / 11.1% diluted eclipse depths) or a tighter low-mass pair.
- **Mardling & Aarseth (2001) hierarchical stability:**
  - Period ratio $P_{\rm out} / P_{\rm in} = 2687.21 / 1.079985 = 2488.2$.
  - For $M_{AB} = 2.4\,M_\odot, M_3 = 1.233\,M_\odot$: $a_{\rm in} = 0.0276\text{ AU}$, $a_{\rm out} = 5.815\text{ AU}$, outer periastron distance $R_{\rm peri}^{\rm out} = a_{\rm out}(1 - e_{\rm out}) = 2.177\text{ AU}$.
  - Actual hierarchy ratio $R_{\rm peri}^{\rm out} / a_{\rm in} = 78.9$, exceeding the strictest coplanar ($i_{\rm mut} = 0^\circ$) Mardling-Aarseth critical threshold $(R_{\rm peri}^{\rm out} / a_{\rm in})_{\rm crit} = 4.89$ by a **safety factor of `16.2x`** (`16.1x–16.2x` across $M_{AB} = 1.6\text{–}3.0\,M_\odot$). Dynamically rock-solid.
- **Dynamical ETV vs. LTTE contribution (Borkovits et al. 2015):**
  - Characteristic $P_{\rm out}$-timescale dynamical ETV scale $\mathcal{A}_{\rm dyn} = \frac{1}{2\pi}\frac{M_3}{M_{123}}\frac{P_{\rm in}^2}{P_{\rm out}}(1 - e_{\rm out}^2)^{-3/2} = 4.00\text{–}4.78\text{ s}$ ($4.26\text{ s}$ at $M_{AB} = 2.4\,M_\odot$). For a circular inner binary ($e_{\rm in} \approx 0$), the coplanar quadrupole dynamical perturbation vanishes and the non-coplanar circular maximum $\frac{3}{4}\sin^2 i_{\rm mut}\,\mathcal{A}_{\rm dyn}$ is **`<= 3.20 s` (`0.325%` of `A_LTTE = 984.5 s`)**, well below the `23.2 s` per-eclipse timing scatter. Pure Keplerian LTTE modeling is completely justified.
- **`chi2_red` and RMS consistency with formal errors:**
  - Median formal parabola timing error is `17.13 s` (mean `17.39 s`); Keplerian LTTE residual RMS is `23.21 s`, yielding unscaled $\chi^2 = 1248.80$ for `dof = 736` (**`chi2_red = 1.6967`**, matching claimed `1.70`).
  - The error scale factor is modest (`1.3026x`), corresponding to `15.66 s` (`1.81e-4 d`) of extra quadrature scatter — typical of 2-min/FFI TESS SPOC out-of-eclipse stellar/photometric jitter and finite-cadence phase sampling. Across all 19 sectors, sector-mean LTTE residuals show no coherent systematic drift (std of sector means `2.59 s`, max `|mean| = 4.54 s`).

---

## 3. Live Gaia DR4 60" Cone, Blend & Astrometric Triple Audit

Live ADQL queries to `gaiadr4.gaia_source`, `gaiadr4.vari_eclipsing_binary`, `gaiadr4.vari_classifier_result`, `gaiadr4.nss_two_body_orbit`, `gaiadr4.nss_acceleration_astro`, and `gaiadr4.nss_vim_fl` within `60"` of `(104.2454, -59.1611)` returned **`15` sources**:

1. **On-target confirmation — `Gaia DR4 5480636311333638272` (`sep = 0.05"`):**
   - `G = 11.7441 mag`, `plx = 1.1868 ± 0.0230 mas`, `pm = (-2.64, +8.90) mas/yr`, `Teff = 6776.0 K`.
   - **`phot_variable_best_class = 'ECL'`**, `vari_classifier_result` `ECL` probability `0.9991` (`OvrCv`) / `0.9989` (`Ovr`).
   - **`gaiadr4.vari_eclipsing_binary`:** `frequency = 0.92592966 d^-1` $\implies$ **`P = 1.079996 d` (`1.0800 d`)**, `classification_score = 1.000`.
   - **`gaiadr4.nss_two_body_orbit`:** `solution_type = 'EclipsingBinary'`, **`period = 1.07999565 d`**, `eccentricity = 0.0` (note: Gaia DR4 NSS catalogs only the `1.0800 d` inner EB and does *not* have an outer `2,687 d` orbital solution in `nss_two_body_orbit`, `nss_acceleration_astro`, or `nss_vim_fl`).
   - **Astrometric multiplicity confirmed on-target:** **`RUWE = 2.6553` (`2.66`)** and **`astrometric_excess_noise = 0.4049 mas`**. At $\varpi = 1.1868\text{ mas}$, our ETV-derived inner-binary reflex semi-major axis $a_{AB}\sin i_{\rm out} = 1.973\text{ AU}$ subtends $\alpha_{AB}\sin i_{\rm out} = 2.34\text{ mas}$ (photocenter wobble $\sim 0.8\text{–}2.0\text{ mas}$ after third-light weighting over the 7.36-yr orbit), quantitatively explaining Gaia DR4's `RUWE = 2.66` and `0.405 mas` excess astrometric noise on the exact EB source.

2. **Neighbor & TESS aperture blend audit (`14` neighbors within `60"`):**
   - To produce the observed `11.14%` TESS eclipse depth even via a 100%-deep total eclipse, a contaminating star would need $\Delta G \le 2.25\text{ mag}$ ($G \le 14.00\text{ mag}$; or $G \le 13.10\text{ mag}$ for a 50%-deep equal-star EB).
   - **Only ONE neighbor within `60"` is brighter than `G = 16.5 mag`:** `Gaia DR4 5480636311332547328` at **`sep = 8.13"`**, with `G = 12.251 mag` ($\Delta G = +0.51\text{ mag}$), `plx = 1.1326 ± 0.0044 mas`, `pm = (-2.58, +8.93) mas/yr`, `Teff = 7688 K`, **`RUWE = 0.9912`**, and **`phot_variable_best_class = None`** (absent from `vari_eclipsing_binary`, `vari_classifier_result`, and `nss_*`).
   - Because Gaia cleanly resolves `8.13"` (`>80x` Gaia's PSF), Gaia proves beyond doubt that:
     - The `8.13"` neighbor (`5480636311332547328`) is a **co-moving wide outer companion** ($\Delta\mu = 0.07\text{ mas yr}^{-1}$, projected separation `~7,180 AU`, making the full system a `2+1+1` hierarchical quadruple!) that is **astrometrically single (`RUWE = 0.9912`) and photometrically constant (`var = None`)**.
     - In TESS's `21"/px` SPOC aperture, `5480636311332547328` contributes only constant flux dilution (stable eclipse depths across all 19 sectors: primary median `0.1122 ± 0.0044`, secondary median `0.1106 ± 0.0044`) and **cannot** generate either the `1.0800 d` eclipses or the `984.5 s` ETV signal.
   - All remaining `13` sources within `60"` have `G = 16.5` to `20.9 mag` (none within `21"` other than the `8.13"` star; next closest is `25.26"` at `G = 19.515 mag`), `var = None`, and zero entries in `vari_eclipsing_binary`.

---

## Final Verdict

**`pass: true`** — Every physics, timing, stability, and Gaia DR4 blend/astrometric test passes cleanly. `TIC 279323859` (`Gaia DR4 5480636311333638272`) is an unambiguously on-target, dynamically stable (`16.2x` Mardling-Aarseth safety factor), pure-LTTE (`A_dyn / A_LTTE <= 0.36%`) hierarchical triple (`P_in = 1.07998528 d`, `P_out = 2687.2 ± 39.7 d`, `e_out = 0.6256 ± 0.0056`, `A_LTTE = 984.5 ± 10.9 s`, `f(M_3) = 0.1419 ± 0.0063 M_sun`), independently corroborated on-target by Gaia DR4 (`EclipsingBinary` at `P = 1.0800 d` AND `RUWE = 2.66`), with an additional wide co-moving constant companion resolved by Gaia DR4 at `8.13"` (`7.2 kAU`).

pass: true
