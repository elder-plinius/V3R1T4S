# Null Test — Full-Catalog Shuffled-Sky & Fixed-Sky Monte Carlo

- **Primary null (50,000 trials, seed `20261211`, all `5,076,891` pairs per trial):**
  - Preserves CHIME's exact `(Dec, dec_err, ra_err)` exposure distribution, draws `RA ~ Uniform(0, 360)`, and permutes `(dm_fitb, dm_fitb_err)` across all `N = 3,187` clean finite one-offs.
  - Observed `FRB20200511C + FRB20211128E`: `log B = 19.1697` (`B = 2.115e8`).
  - Null trials reaching `max(log B) >= 19.1697`: **`15 / 50,000` (`FAP = 3.0e-4 < 1e-3`)**.
  - Joint geometric match (`sep <= 23.86"`, `|ΔDM| <= 0.177 pc/cm^3`): **`0 / 50,000` (`FAP < 2.0e-5`)**.
  - Rounded non-tuned box (`sep <= 0.01 deg`, `|ΔDM| <= 0.5 pc/cm^3`): **`9 / 50,000` (`FAP = 1.8e-4`)**.
- **Independent Skeptic 1 null (`30,000` trials, seed `20261210`):**
  - All 9 KDE bandwidth combinations: `FAP = 2.0e-4` to `2.7e-4` (95% Clopper-Pearson upper bounds `<= 4.81e-4`).
  - 3 non-KDE empirical estimators (Histogram 100/5, Histogram 200/10, Adaptive kNN): `FAP = 1.67e-4` to `2.33e-4`.
- **Independent Skeptic 2 null (`20,000` shuffled-sky + `50,000` fixed-sky `DM_exc`-permuted trials):**
  - Empirical CHIME `R_cc`: **`0 / 20,000`** (shuffled-sky) and **`0 / 50,000`** (`< 2.0e-5`, fixed-sky preserving all NS FFT beam quantization and RA exposure).
  - Empirical Fellegi-Sunter `W_FS = 21.94`: **`0 / 20,000`** (shuffled-sky) and **`7 / 50,000 = 1.40e-4`** (fixed-sky).
  - Known Cat 2 repeater recovery benchmark: **`75 / 77 = 97.4%`** clean (`81 / 83 = 97.6%` all non-sidelobe) at `R_cc_src < 0.05`.
