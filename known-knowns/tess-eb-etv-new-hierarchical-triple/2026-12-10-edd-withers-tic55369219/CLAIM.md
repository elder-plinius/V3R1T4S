# Claim Package — `tess-eb-etv-tic-55369219-hd-34001`

- **Target ID:** `tess-eb-etv-new-hierarchical-triple` (full win)
- **System:** **`TIC 55369219`** = **`HD 34001`** = **`Gaia DR3/DR4 4760746504864058112`** (`RA = 77.50849 deg`, `Dec = -61.59972 deg`, `Tmag = 9.26`, live Villanova TESS EB catalog entry `https://tessebs.villanova.edu/55369219`, SHA-256 `f564ddd7b61cd63a9a4797f4b7991c307182c4dddee398e223b9b486dd5653be`).
- **Note on inner period:** The Villanova catalog lists half the true orbital period (`1.979596 d`); Gaia DR3 `nss_two_body_orbit` (`SB2`, `P = 3.95897 d`, `e = 0.020`, `sig = 123.8`) and our 30-sector TESS eclipse timing establish the true inner period **`P_in = 3.95910731 ± 0.00000015 d`** (`68` primary + `145` secondary = `213` eclipses across `30` SPOC sectors spanning `2,652.61 d`, BTJD `1386–4046`).
- **Claimed Third-Body LTTE Solution:**
  - Outer period: **`P_out = 624.30 ± 0.81 d`** (**`4.25` full outer cycles covered**; criterion `>= 1.5` cycles).
  - Outer eccentricity & argument of periastron: **`e_out = 0.2655 ± 0.0146`**, **`omega = -106.5 ± 3.3 deg`**.
  - LTTE semi-amplitude: **`A_LTTE = 297.71 ± 2.91 s`** (**`102.3 sigma`**; `a_AB sin i = 0.5965 AU`, outer mass function **`f(m3) = 0.0727 M_sun`**).
  - Model preference: **Honest-sigma (`chi2_red = 1.0`) `ΔBIC = 15,118.2`** over linear-plus-quadratic ephemeris (criterion `ΔBIC > 20`).
  - Residual RMS: drops from **`186.2 s`** (linear) to **`19.0 s`** (Keplerian LTTE), consistent with the `15.7 s` median formal timing uncertainty (criterion 4).
  - Primary/secondary in-phase check: **`r_prim = +0.9948`**, **`r_sec = +0.9946`**, secondary-to-primary amplitude ratio **`0.9934`** (rules out apsidal motion and starspots; criterion 2).
  - Independent cross-mission confirmation: **ESA Gaia DR4 `nss_two_body_orbit`** (`4760746504864058112`, absent from Gaia DR3 as an astrometric orbit) independently detects the exact same outer orbit: **`P_out = 621.84 d`, `e_out = 0.2724`, `significance = 106.26`, `gof = 0.0615`**.
- **Novelty:** Absent from Mitnyan et al. 2024 (`arXiv:2402.01486`), Marcadon & Prša 2024 (`arXiv:2403.07694`), Czavalinga et al. 2023 (`arXiv:2212.02903`), Kostov et al. 2025 (`arXiv:2506.05631`), Borkovits et al. 2025 (`arXiv:2502.09480`), Borkovits/Rappaport triply-eclipsing-triple papers, and arXiv/ADS/web searches for `TIC 55369219`, `HD 34001`, `TYC 8878-1029-1`, `SAO 249206`, and `4760746504864058112`.

Supporting files in this folder: `eclipse_times.csv`, `etv_full_solution.json`.
