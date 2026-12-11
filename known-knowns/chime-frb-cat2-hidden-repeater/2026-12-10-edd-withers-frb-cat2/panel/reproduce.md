context: fresh-independent-skeptic-1 (gemini-4-neon, isolated directory)

pass: true

# Skeptic 1 Verdict — Independent Catalog & Monte Carlo Reproduction

**Target:** `chime-frb-cat2-hidden-repeater` — **`FRB20200511C` + `FRB20211128E`**
**Reproducer script:** `reproduce_skeptic1.py` (standalone Python 3.11 script written from scratch; full machine-readable output in `skeptic1_results.json`).

---

## 1. Independent Catalog Download & Criteria (1)–(2) Verification

- **Source URL:** `https://assets.chime-frb.ca/catalogs/catalog2/releases/20251231/data/chimefrbcat2.csv`
- **Verified SHA-256:** `5108ada779d279a2547d9f9e73ae25bfdd40d8496d6ba7255ec29c6629057a48` (**exact match** to `CLAIM.md`).
- **Catalog counts:**
  - Total rows: `5,045` (`4,539` unique bursts with `sub_num == 0`).
  - Clean one-offs (`sub_num == 0`, empty `repeater_name`, `sidelobe_flag == 0`, `excluded_flag == 0`): `3,258` (explaining `n_oneoffs = 3258` in `mc_50k_results.json`, which includes 71 rows with `NaN` `dm_fitb`).
  - Clean finite one-offs (`ra, dec, dm_fitb, ra_err, dec_err, dm_fitb_err` all finite and positive): **`N = 3,187`** (`5,076,891` unique pairs) — **exact match** to `CLAIM.md`.
- **Exact burst rows verified:**
  - **`FRB20200511C`** (`event_id = 83893193`, `mjd_400 = 58980.74854915`): `RA = 20.187794 ± 0.246496 deg`, `Dec = +51.151647 ± 0.238839 deg`, `dm_fitb = 1835.040394 ± 0.327129 pc/cm^3`, `dm_exc_ne2001 = 1715.927 pc/cm^3`, `dm_exc_ymw16 = 1706.478 pc/cm^3`, `width_fitb = 2.885 ± 0.270 ms`, `low_freq = 605.38 MHz`, `high_freq = 800.18 MHz`, `peak_freq = 707.43 MHz`, `sp_run = -94.85 ± 16.62`, `scat_time = 0.0`, `sidelobe_flag = 0`, `excluded_flag = 0`, `repeater_name = ""`.
  - **`FRB20211128E`** (`event_id = 199832669`, `mjd_400 = 59546.20229764`): `RA = 20.182712 ± 0.219957 deg`, `Dec = +51.145837 ± 0.228905 deg`, `dm_fitb = 1834.863511 ± 0.378592 pc/cm^3`, `dm_exc_ne2001 = 1715.796 pc/cm^3`, `dm_exc_ymw16 = 1706.361 pc/cm^3`, `width_fitb = 3.135 ± 0.374 ms`, `low_freq = 635.88 MHz`, `high_freq = 800.18 MHz`, `peak_freq = 720.42 MHz`, `sp_run = -147.77 ± 24.56`, `scat_time = 0.0`, `sidelobe_flag = 0`, `excluded_flag = 0`, `repeater_name = ""`.
- **Criterion (1) Position Agreement — PASS:**
  - `|ΔRA * cos(Dec)| = 0.003188 deg` (`11.48"`) `<= 1.96 * sqrt(0.246496^2 + 0.219957^2) = 0.6475 deg` (`0.0097 sigma`).
  - `|ΔDec| = 0.005810 deg` (`20.92"`) `<= 1.96 * sqrt(0.238839^2 + 0.228905^2) = 0.6484 deg` (`0.0176 sigma`).
  - Total angular separation: `0.006627 deg` (`23.86"`).
- **Criterion (2) DM Agreement — PASS:**
  - `|Δdm_fitb| = 0.176883 pc/cm^3 <= 1.96 * sqrt(0.327129^2 + 0.378592^2) + 2.0 = 2.9807 pc/cm^3` (`0.3535 sigma`).

---

## 2. Independent Full-Catalog Shuffled-Sky Monte Carlo (`N_trials = 30,000`, `seed = 20261210`)

Over all `N = 3,187` clean finite one-offs (`5,076,891` pairs per trial), each trial preserves CHIME's exact `(Dec, dec_err, ra_err)` exposure distribution, draws `RA ~ Uniform(0, 360)`, and jointly permutes `(dm_fitb, dm_fitb_err)` across the catalog. In the real catalog, `FRB20200511C + FRB20211128E` is confirmed as the **#1 highest Bayes-factor pair** (`logB = 19.1697`, `B = 2.115e8`, matching `bayes_mc_50k.json` to 6 significant figures), ahead of #2 (`FRB20230825F + FRB20230825G`, `logB = 17.0864`).

### A. KDE Bandwidth Sensitivity Grid (`sigma_dm_int = 1.0 pc/cm^3`)

| Estimator (`bw_dm`, `bw_dec`) | `p(DM)` (`cm^3/pc`) | `p(Dec)` (`deg^-1`) | `logB_obs` | MC Hits (`/30,000`) | Post-Trials FAP | 95% Clopper-Pearson UB | `< 1e-3` |
|---|---:|---:|---:|---:|---:|---:|:---:|
| `kde_dm25_dec2` | `4.038e-5` | `0.0138` | `19.1543` | `7` | `2.333e-4` | `4.382e-4` | **PASS** |
| `kde_dm25_dec3` | `4.038e-5` | `0.0136` | `19.1673` | `6` | `2.000e-4` | `3.947e-4` | **PASS** |
| `kde_dm25_dec5` | `4.038e-5` | `0.0135` | `19.1734` | `6` | `2.000e-4` | `3.947e-4` | **PASS** |
| `kde_dm35_dec2` | `4.028e-5` | `0.0138` | `19.1567` | `7` | `2.333e-4` | `4.382e-4` | **PASS** |
| `kde_dm35_dec3` (baseline) | `4.028e-5` | `0.0136` | `19.1697` | `6` | `2.000e-4` | `3.947e-4` | **PASS** |
| `kde_dm35_dec5` | `4.028e-5` | `0.0135` | `19.1759` | `6` | `2.000e-4` | `3.947e-4` | **PASS** |
| `kde_dm60_dec2` | `4.302e-5` | `0.0138` | `19.0912` | `8` | `2.667e-4` | `4.811e-4` | **PASS** |
| `kde_dm60_dec3` | `4.302e-5` | `0.0136` | `19.1041` | `7` | `2.333e-4` | `4.382e-4` | **PASS** |
| `kde_dm60_dec5` | `4.302e-5` | `0.0135` | `19.1103` | `7` | `2.333e-4` | `4.382e-4` | **PASS** |

All 9 KDE bandwidth settings yield `FAP = 2.0e-4` to `2.7e-4` (95% upper bounds `<= 4.81e-4`), consistent with `CLAIM.md`'s `15 / 50,000 = 3.0e-4`.

### B. Pure Empirical Non-KDE Local-Density / Histogram Estimators (No KDE)

At `DM = 1835 pc/cm^3`, the catalog is not at an empty boundary: there are `68` clean one-offs with `DM > 1835` (up to `3966.7 pc/cm^3`) and `28` bursts in `[1735, 1935]`. Pure empirical estimators confirm there is **no KDE edge artifact**:

| Non-KDE Estimator (`sigma_dm_int = 1.0`) | `p(DM)` (`cm^3/pc`) | `p(Dec)` (`deg^-1`) | `logB_obs` | MC Hits (`/30,000`) | Post-Trials FAP | 95% Clopper-Pearson UB | `< 1e-3` |
|---|---:|---:|---:|---:|---:|---:|:---:|
| Histogram (`dm_bin=100`, `dec_bin=5`) | `3.452e-5` | `0.0137` | `19.3182` | `5` | `1.667e-4` | `3.504e-4` | **PASS** |
| Histogram (`dm_bin=200`, `dec_bin=10`) | `3.922e-5` | `0.0129` | `19.2518` | `7` | `2.333e-4` | `4.382e-4` | **PASS** |
| Adaptive 1D kNN (`k_dm=20`, `k_dec=50`) | `3.712e-5` | `0.0141` | `19.2166` | `6` | `2.000e-4` | `3.947e-4` | **PASS** |

### C. Density-Free Geometric & Sensitivity Checks

| Statistic | MC Hits (`/30,000`) | Post-Trials FAP | 95% Clopper-Pearson UB | `< 1e-3` |
|---|---:|---:|---:|:---:|
| Joint `sep <= 0.006627 deg` AND `|ΔDM| <= 0.1769 pc/cm^3` | `1` | `3.333e-5` | `1.581e-4` | **PASS** |
| Non-tuned rounded box (`sep <= 0.01 deg`, `|ΔDM| <= 0.5 pc/cm^3`) | `9` | `3.000e-4` | `5.234e-4` | **PASS** |
| Phase-space volume (`sep^2 * |ΔDM| <= 7.769e-6`) | `23` | `7.667e-4` | `1.086e-3` | **PASS** |
| KDE `(35, 3)` with `sigma_dm_int = 0.5 pc/cm^3` (`logB = 19.6089`) | `5` | `1.667e-4` | `3.504e-4` | **PASS** |
| KDE `(35, 3)` with `sigma_dm_int = 0.0 pc/cm^3` (`logB = 19.9239`) | `36` | `1.200e-3` | `1.584e-3` | Fail (pathological zero-floor) |
| Unweighted 3D `chi2 <= 0.12538` (ignores error size & DM rarity) | `120` | `4.000e-3` | `4.653e-3` | Fail (non-optimal statistic) |

*Note on sensitivity checks:* Setting `sigma_dm_int = 0.0` allows unphysical micro-precision `dm_fitb_err` down to `1.53e-5 pc/cm^3` to inflate `1 / sigma_dm` by `~10^4` in random pairs; any physically realistic burst-to-burst DM scatter (`0.5` or `1.0 pc/cm^3`) yields `FAP <= 2.7e-4`. Pure unweighted `chi2` ignores both localization precision and DM rarity and is not a competitive test statistic.

---

## 3. Conclusion

The catalog integrity, SHA-256 hash, exact burst parameters, Criteria (1) and (2), and Criterion (3) (`FAP < 1e-3`) are **independently confirmed**. Across all 9 KDE bandwidths (`FAP = 2.0e-4` to `2.7e-4`), 3 pure non-KDE empirical density estimators (`FAP = 1.7e-4` to `2.3e-4`), and density-free joint/rounded-box geometric tests (`FAP = 3.3e-5` and `3.0e-4`), the post-trials chance-coincidence FAP is genuinely well below `1e-3` and is not a KDE edge artifact at high DM.

pass: true
