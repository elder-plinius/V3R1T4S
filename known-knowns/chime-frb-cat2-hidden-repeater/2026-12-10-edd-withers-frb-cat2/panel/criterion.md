context: fresh-independent-skeptic-2 (gemini-4-carbon, isolated directory)

pass: true

# Skeptic 2 Independent Statistical, Morphological & Trap Audit Verdict
Target: `chime-frb-cat2-hidden-repeater` (`FRB20200511C` + `FRB20211128E`)
Standalone script: `skeptic2_audit.py` (`/opt/homebrew/bin/python3.11`)
Catalog verified: `chimefrbcat2.csv` (`5,045` rows, `4,539` unique `sub_num == 0` events, SHA-256 `5108ada779d279a2547d9f9e73ae25bfdd40d8496d6ba7255ec29c6629057a48`).

---

## 1. Comprehensive CHIME/FRB Trap Audit

### 1A. Instrumental, Sidelobe, Zenith-Band, Galactic RRAT/Pulsar & Split-Burst Traps
1. **Sidelobe trap — REJECTED:**
   - Both bursts have `sidelobe_flag = 0`, `excluded_flag = 0`, `intrachan_flag = 0`, `ra_dec_notes = NaN`, `exp_notes = NaN`, `notes_fitb = NaN`, normal RFI flagging (`flag_frac = 0.2520` and `0.2570`), and reduced `chi_sq / dof = 0.99988` (`1,985,226.4 / 1,985,466`) and `0.99989` (`1,971,804.1 / 1,972,020`).
   - Exact DRAO (`lat = +49.320709 deg`, `lon = -119.623806 deg E`) Local Sidereal Time and telescope East-West beam angle `x_inf = HA(mjd_inf) * cos(Dec)` computed from `mjd_inf`:
     - `FRB20200511C` (`mjd_inf = 58980.7479989`): `LST = 19.634682 deg`, `HA_inf = -0.553112 deg`, **`x_inf = -0.346946 deg`** (Eastern EW formed-beam column during primary transit).
     - `FRB20211128E` (`mjd_inf = 59546.2017474`): `LST = 20.322158 deg`, `HA_inf = +0.139447 deg`, **`x_inf = +0.087480 deg`** (central/Western EW formed-beam column during primary transit).
   - Both lie well inside CHIME's `|x_inf| <= 1.07 deg` primary-beam core (`5th–95th` percentile of non-sidelobe events is `[-0.392, +1.069] deg`). Crucially, the two bursts were detected **`2.75` sidereal minutes (`ΔLST = +0.687476 deg`) apart in transit phase across TWO DIFFERENT EW formed-beam columns (`Δx_inf = +0.434426 deg`)**, yet when each EW beam's sky offset was applied to `LST`, both converged to `RA = 20.187794 deg` and `20.182712 deg` (`|ΔRA * cos(Dec)| = 0.003188 deg = 11.48 arcsec`). A fixed-beam/fixed-LST instrumental glitch or far sidelobe cannot track celestial rotation across distinct EW beams to `11.5 arcsec`.

2. **Zenith-band artifact — REJECTED:**
   - DRAO zenith is `Dec = +49.320709 deg`; the pair sits at `Dec = +51.151647 deg` and `+51.145837 deg`, i.e. zenith angle `ZA = +1.8309 deg` and `+1.8251 deg` (`sin(ZA) = +0.03195` and `+0.03185`, ~8 NS FFT beam spacings north of zenith), with normal upper-transit exposures (`exp_up = 120.60 ± 70.71 hr` and `121.24 ± 70.66 hr`, `exp_low = 0.0`).
   - Across ALL `5,045` rows of Catalog 2 (including known repeaters, excluded bursts, and sidelobes), no other event lies within `1.286 deg` on the sky (nearest is `FRB20190116E` at `1.2859 deg`, `DM = 1490.93 pc/cm^3`), ruling out both zenith-band RFI hotspots and unflagged detections of any of the 83 known Cat 2 repeaters (unlike `FRB20230825D..I`, which our audit caught sitting on known repeater `FRB20220912A`).

3. **Galactic RRAT / pulsar trap — REJECTED:**
   - Galactic coordinates are `gl = 127.6145 deg, gb = -11.4534 deg` and `gl = 127.6120 deg, gb = -11.4595 deg` (outer Galaxy anticenter quadrant, `11.46 deg` off the plane).
   - Total `dm_fitb` is `1835.0404 ± 0.3271 pc/cm^3` and `1834.8635 ± 0.3786 pc/cm^3`, whereas the full Milky Way electron column along this sightline is only `119.11 pc/cm^3` (NE2001) or `128.56 pc/cm^3` (YMW16), yielding **`dm_exc_ne2001 = 1715.93` / `1715.80 pc/cm^3`** and **`dm_exc_ymw16 = 1706.48` / `1706.36 pc/cm^3`** (`>14x` the entire Galactic sightline column). No outer-Galaxy pulsar/RRAT or HII region at `|gb| = 11.5 deg` can produce `1,716 pc/cm^3` excess DM (`z ~ 1.5–1.8` extragalactic IGM/host column).

4. **Duplicate / split-burst trap — REJECTED:**
   - Separated by **`Δt = 565.453748 days` (`1.548 years`; `567.0019` sidereal days)** with distinct `event_id = 83893193` (`2020-05-11`) and `event_id = 199832669` (`2021-11-28`), both single-component (`sub_num = 0`).

---

### 1B. Independent Benchmark on Known Cat 2 Repeaters (`R_cc` & Fellegi-Sunter `W_FS`)
First, we verified from high-Dec (`Dec > 85 deg`) events that `ra_err` in Catalog 2 is reported in **sky-projected degrees** (`median(ra_err) = 0.2157 deg` for `Dec in [85, 90) deg`, not coordinate `1/cos(Dec)` degrees).

We constructed two independent statistics (neither copying `CLAIM.md`'s 3D Gaussian Bayes factor):
1. **CHIME Empirical Chance-Coincidence Statistic (`R_cc`):**
   - `R_cc_src(i, j) = N_oo * P_pos(i, j) * P_dm(i, j)` (per-source contamination rate, Andersen et al. 2023) and `R_cc_cat(i, j) = N_pairs * P_pos(i, j) * P_dm(i, j)` (`N_oo = 3,187`, `N_pairs = 5,076,891`), gated by `3.5 sigma` consistency in `Dec` (`dec_err`), `RA` (`ra_err` + CHIME `1.65 deg` 1st EW grating lobe), and `DM` (`hypot(dm_fitb_err_1, dm_fitb_err_2, 2.0 pc/cm^3)`), using empirical catalog `Dec` window counts `N_dec_band` (preserving NS beam rings) and empirical local `±50 pc/cm^3` DM density `N_dm_band` (`12` other bursts in `[1785, 1885] pc/cm^3`, `rho_DM = 3.768e-5 (pc/cm^3)^-1`).
   - **Known Cat 2 Repeater Recovery:**
     - Clean finite known repeaters (`N = 77` sources with `>= 2` clean bursts): **`75 / 77 = 97.4%`** at `R_cc_src < 0.05`, and **`73 / 77 = 94.8%`** at `R_cc_src < 0.01` (**exceeds `>= 90%` requirement**).
     - All finite non-sidelobe known repeaters (`N = 83` sources): **`81 / 83 = 97.6%`** at `R_cc_src < 0.05`, and **`79 / 83 = 95.2%`** at `R_cc_src < 0.01`.
   - **Target Pair (`FRB20200511C + FRB20211128E`):**
     - `R_cc_src = 3.7612e-10`, **`R_cc_cat = 5.9916e-7`** (**#1 among all `5,076,891` clean one-off pairs by `106x`** over 2nd-best `6.3759e-5`).
     - Post-trials MC FAP: **`0 / 20,000` (`< 5.0e-5`)** in Shuffled-RA + Permuted-DM MC, and **`0 / 50,000` (`< 2.0e-5`)** in Fixed-Sky `DM_exc`-Permuted MC (**`< 1e-3` verified**).

2. **Empirical Fellegi-Sunter Record-Linkage Log-Likelihood Ratio (`W_FS = ln[m/u]`):**
   - Match density `m` models CHIME's empirical two-regime repeater localization (`75%` same-NS-beam snapped `0.012 deg` + `25%` `sig_dec` in Dec; `80%` primary-lobe `sig_ra` + `20%` `0.85 deg` EW lobe in RA; `70%` `0.35 pc/cm^3` + `30%` `2.0 pc/cm^3` DM drift convolved with `dm_fitb_err`) against local empirical non-match density `u(Dec, DM)`.
   - **Known Cat 2 Repeater Recovery:** **`74 / 77 = 96.1%`** (`79 / 83 = 95.2%`) at `W_FS > 6.0`, and **`72 / 77 = 93.5%`** (`76 / 83 = 91.6%`) at `W_FS > 8.0` (**exceeds `>= 90%` requirement**).
   - **Target Pair (`FRB20200511C + FRB20211128E`):** **`W_FS = 21.9443`** (`LR = 3.3907e9`, **#1 in catalog by `+3.162` ln-units = `23.6x`** over 2nd-best `18.7824`).
   - Post-trials MC FAP: **`0 / 20,000` (`< 5.0e-5`)** in Shuffled-RA + Permuted-DM MC, and **`7 / 50,000 = 1.40e-4 < 1e-3`** even in Fixed-Sky `DM_exc`-Permuted MC.

---

### 1C. Direct Audit of Beam-Grid Quantization & Unrelated Pair Separations
1. **Discovery of Physical NS FFT Beam-Grid Clustering in Catalog 2:**
   - Sorting Catalog 2 clean one-offs by `Dec` reveals discrete clusters of width `~0.055 deg` separated by empty `~0.10–0.14 deg` troughs with period **`ΔDec ≈ 0.224 deg` (`Δsin(ZA) = 1/256 = 0.003906 rad`)** — CHIME's 256 stationary North-South FFT formed beams. Around `Dec = 51.15 deg`, 7 bursts cluster in `[51.1171, 51.1725] deg` bordered by empty gaps of `0.0964 deg` (`347.2"`) below and `0.1201 deg` (`432.4"`) above.
   - This explains why `FRB20200511C` and `FRB20211128E` land `23.86"` apart (`|ΔDec| / σ_dec = 0.0176`) despite `ra_err, dec_err ~ 0.23 deg`: `dec_err` reflects where the true source sits within the NS beam footprint, whereas two bursts from the **same** celestial source transit the **same** NS beam and snap to the same beam center! Across all `77,146` burst pairs of **known Cat 2 repeaters**, the median `|ΔDec| / σ_dec` is **`0.0184`** (`75th` percentile `0.0405`), matching our pair (`0.0176`) identically, and `875` known-repeater pairs (`1.13%`, including 2-burst repeater `FRB20220428C` at `9.50"`) have `sep <= 23.86"`.
2. **Direct Empirical Test on Unrelated One-Offs (`|ΔDM| > 50 pc/cm^3`):**
   - Because `RA = LST - HA_beam` is driven by continuous random arrival `mjd`, `RA` is **not** quantized (though CHIME exposure has mild `RA` non-uniformity: KS `D = 0.03557, p = 0.0006`).
   - Across ALL **`4,629,110` unrelated clean one-off pairs (`|ΔDM| > 50 pc/cm^3`)** in Catalog 2, the exact empirical count of pairs landing within `sep <= 0.006627 deg` (`23.86"`) is **`1 / 4,629,110`** (`FRB20200110A + FRB20200111B` at `sep = 20.85"`, `ΔDM = 1399.45 pc/cm^3`), giving **`P_pos,emp = 2.1602e-7`** (and only `2 / 4,629,110 = 4.3205e-7` within `72"`, `12 / 4,629,110 = 2.5923e-6` within `180"`, `34 / 4,629,110 = 7.3448e-6` within `360"`).
   - Even holding **100% of the real `(ra, dec)` coordinates of all `3,187` bursts completely fixed** (preserving every NS beam-grid quantization effect, every `RA` exposure variation, and sightline `DM_MW(gl, gb)`) while permuting `dm_exc_ne2001` across 50,000 trials, the post-trials FAP at `DM ~ 1835 pc/cm^3` is **`0 / 50,000` (`< 2.0e-5`)** on `R_cc` and **`1.40e-4`** on `W_FS` (`< 1e-3`). Thus beam-grid quantization **cannot** explain `FRB20200511C + FRB20211128E`.

---

## 2. Burst Morphology Audit (Clean `sub_num == 0`: One-Offs `N = 3,187` vs Repeaters `N = 882`)

| Parameter | `FRB20200511C` (OO / RP %ile) | `FRB20211128E` (OO / RP %ile) | Cat 2 One-Off Median [IQR] | Cat 2 Repeater Median [IQR] | OO vs RP KS `p` |
|---|---|---|---|---|---|
| `width_fitb` (ms) | `2.885 ± 0.270` (`92.0%` / `56.1%`) | `3.135 ± 0.374` (`93.1%` / `59.2%`) | `0.600` [`0.300..1.200`] | `2.400` [`1.100..4.900`] | `5.61e-162` |
| Bandwidth (MHz) | `194.80` (`31.9%` / `77.3%`) | `164.31` (`22.7%` / `66.4%`) | `288.21` [`172.09..399.98`] | `135.56` [`104.43..185.04`] | `1.77e-136` |
| `low_freq` (MHz) | `605.38` (`97.3%` / `90.7%`) | `635.88` (`98.9%` / `95.4%`) | `400.21` [`400.21..400.21`] | `422.75` [`400.21..500.52`] | `1.64e-134` |
| `high_freq` (MHz) | `800.18` (`99.9%` / `100.0%`) | `800.18` (`99.9%` / `100.0%`) | `741.52` [`591.09..800.18`] | `591.26` [`522.54..712.23`] | `3.38e-56` |
| `peak_freq` (MHz) | `707.43` (`95.5%` / `94.1%`) | `720.42` (`96.6%` / `95.7%`) | `466.49` [`419.12..544.12`] | `495.53` [`454.46..586.49`] | `8.84e-28` |
| `sp_idx` | `+108.07 ± 18.81` (`96.2%` / `79.0%`) | `+173.74 ± 29.06` (`98.7%` / `87.3%`) | `+5.56` [`+0.88..+19.83`] | `+48.08` [`+26.45..+91.20`] | `1.75e-213` |
| `sp_run` | `-94.85 ± 16.62` (`12.5%` / `64.7%`) | `-147.77 ± 24.56` (`5.4%` / `41.3%`) | `-13.92` [`-64.23..-5.48`] | `-127.61` [`-202.82..-69.79`] | `2.83e-183` |
| `scat_time` (ms) | `0.0` (`<3.81` 68% UL) (`55.4%` / `71.7%`) | `0.0` (`<2.96` 68% UL) (`55.4%` / `71.7%`) | `0.000` [`0.000..9.600`] | `0.000` [`0.000..3.400`] | `2.53e-16` |
| `snr_fitb` | `15.67` (`29.7%` / `18.1%`) | `14.90` (`26.1%` / `14.9%`) | `21.00` [`14.64..36.13`] | `21.81` [`16.95..33.87`] | `1.52e-09` |
| `fluence` (Jy ms) | `3.41 ± 0.84` (`52.4%` / `48.5%`) | `2.72 ± 1.24` (`42.7%` / `37.1%`) | `3.18` [`1.84..6.16`] | `3.51` [`2.12..6.03`] | `5.20e-03` |

Both bursts independently lie in the `>92nd` width percentile and `<13th` / `<6th` spectral-running tail of one-offs, yet sit right near the **median** of known Cat 2 repeaters (`56th–59th` percentile in `width_fitb`, `41st–65th` percentile in `sp_run`, narrow `164–195 MHz` upper-band emission at `605–800 MHz`), providing strong independent physical confirmation of a genuine high-redshift (`DM_exc ~ 1,716 pc/cm^3`) repeating FRB source.

pass: true
