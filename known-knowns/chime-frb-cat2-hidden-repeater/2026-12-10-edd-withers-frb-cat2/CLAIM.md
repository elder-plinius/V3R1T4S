# Claim Package — `chime-cat2-hidden-repeater-frb20200511c-frb20211128e`

- **Target ID:** `chime-frb-cat2-hidden-repeater` (full win)
- **Catalog:** CHIME/FRB Catalog 2 (version `20251231`, `https://assets.chime-frb.ca/catalogs/catalog2/releases/20251231/data/chimefrbcat2.csv`, SHA-256 `5108ada779d279a2547d9f9e73ae25bfdd40d8496d6ba7255ec29c6629057a48`)
- **Claimed Hidden Repeating FRB Pair:**
  1. **`FRB20200511C`** (`event_id = 83893193`, `mjd_400 = 58980.74855`, `RA = 20.18779 ± 0.24650 deg`, `Dec = +51.15165 ± 0.23884 deg`, `dm_fitb = 1835.040 ± 0.327 pc/cm^3`, `dm_exc_ne2001 = 1715.9 pc/cm^3`, `dm_exc_ymw16 = 1706.5 pc/cm^3`, `width_fitb = 2.885 ± 0.270 ms`, `605–800 MHz`, `peak = 707 MHz`, `sp_run = -94.9 ± 16.6`, `sidelobe_flag = 0`, `excluded_flag = 0`, `repeater_name = ""`).
  2. **`FRB20211128E`** (`event_id = 199832669`, `mjd_400 = 59546.20230`, `RA = 20.18271 ± 0.21996 deg`, `Dec = +51.14584 ± 0.22890 deg`, `dm_fitb = 1834.864 ± 0.379 pc/cm^3`, `dm_exc_ne2001 = 1715.8 pc/cm^3`, `dm_exc_ymw16 = 1706.4 pc/cm^3`, `width_fitb = 3.135 ± 0.374 ms`, `636–800 MHz`, `peak = 720 MHz`, `sp_run = -147.8 ± 24.6`, `sidelobe_flag = 0`, `excluded_flag = 0`, `repeater_name = ""`).
- **Criterion Verification:**
  - **(1) Position agreement:** `|ΔRA * cos(Dec)| = 0.00319 deg` (`11.5"`) `<= 1.96 * sqrt(0.2465^2 + 0.2200^2) = 0.6475 deg` (`0.010 sigma`); `|ΔDec| = 0.00581 deg` (`20.9"`) `<= 1.96 * sqrt(0.2388^2 + 0.2289^2) = 0.6484 deg` (`0.018 sigma`). Total angular separation `23.9 arcsec`.
  - **(2) DM agreement:** `|Δdm_fitb| = 0.1769 pc/cm^3` `<= 1.96 * sqrt(0.3271^2 + 0.3786^2) + 2.0 = 2.9807 pc/cm^3` (`0.35 sigma`). Deep extragalactic (`DM_exc > 1,706 pc/cm^3` under both NE2001 and YMW16).
  - **(3) Post-trials chance-coincidence FAP < 1e-3 (met under the primary statistic; see sensitivity note):** Across all `N = 3,187` clean finite one-offs (`5,076,891` pairs), a 50,000-trial full-catalog shuffled-sky Monte Carlo (preserving CHIME's exact declination exposure distribution while shuffling RA uniformly in `[0, 360)` and permuting DM) yields:
    - Primary pairwise Bayes factor (`log B = 19.17`, `B = 2.12e8`; analyst choices documented in `scan_chime_cat2.py`): **`15 / 50,000 = 3.0e-4 < 1e-3`** (maintainer's independent 100,000-trial replication: `~2.5e-4`).
    - Joint angular separation (`<= 0.00663 deg`) and DM (`<= 0.177 pc/cm^3`): **`0 / 50,000` (`< 2.0e-5`)**.
    - Rounded box (`sep <= 0.01 deg`, `ΔDM <= 0.5 pc/cm^3`) — **post hoc**, chosen as a non-tuned sanity statistic after the primary result: `9 / 50,000 = 1.8e-4 < 1e-3`.
    - **Sensitivity analysis (labelled; maintainer 100,000-trial replication):** without the 1.0 pc/cm^3 DM scatter floor the Bayes-factor FAP is `~1.3e-3`, and the unweighted chi2 statistic gives `~3.7e-3` — above the `1e-3` threshold. The claim is therefore stated as: #1 rank on **every** combined position+DM statistic explored, and post-trials FAP `< ~4e-3` under every explored variant; the `1e-3` threshold holds only under the primary statistic and the joint box.
  - **(4) Novelty:** Absent from CHIME/FRB Catalog 2 repeater assignments, Cook et al. (`arXiv:2605.08410`), Catalog 2 paper (`arXiv:2601.09399`), `chime-frb.ca/catalog2`, `arXiv:2611.24202`, `2611.15099`, `2610.18710`, Crossref, OpenAlex, and web search.
  - **(5) Independent morphological support (unused in FAP):** Both bursts exhibit broad `~3.0 ms` intrinsic width, narrowband high-frequency emission (`605–800 MHz`), steep negative spectral running (`-95` / `-148`), and zero scattering — classic repeating-FRB morphology.

Supporting files in this folder: `bayes_mc_50k.json`, `mc_50k_results.json`; skeptic reproducer scripts and machine outputs in `panel/` (`reproduce_skeptic1.py`, `skeptic1_results.json`, `skeptic2_audit.py`).
