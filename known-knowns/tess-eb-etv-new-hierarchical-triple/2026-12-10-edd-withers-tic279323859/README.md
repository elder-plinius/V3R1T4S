# New High-Eccentricity Hierarchical Triple Star System from TESS Eclipse-Timing Variations: `TIC 279323859` (`UCAC4 155-008982`)

## What

Full win on tess-eb-etv-new-hierarchical-triple (TIC 279323859 / UCAC4 155-008982: 744 TESS SPOC eclipses across 19 sectors, P_in=1.07998528 d, global-minimum P_out=2687.61+-39.72 d with 88.8% phase coverage, e_out=0.6256+-0.0056, omega=353.15+-1.40 deg, T_p=3719.87 BTJD, A_LTTE=984.62+-10.93 s at 90.1 sigma, f(m3)=0.1419 M_sun, honest dBIC=21381.0, in-phase r_prim=+0.9992 / r_sec=+0.9991).

We report a previously unpublished, high-eccentricity third-body light-travel-time effect (LTTE) solution for the southern eclipsing binary **`TIC 279323859`** (`UCAC4 155-008982`, `Gaia DR3/DR4 5480636311333638272`, `T = 11.42`, `Gaia DR4 RUWE = 2.66`, live Villanova TESS EB entry `https://tessebs.villanova.edu/279323859`). Across `19` TESS SPOC 2-minute sectors spanning `2,387.85 d` (2019–2025, `744` eclipses: `371` primary + `373` secondary), both primary (`r = +0.9992`) and secondary (`r = +0.9991`, amplitude ratio `0.9997`) eclipse times oscillate strictly in phase on an eccentric **`P_out = 2,687.61 ± 39.72 d`** outer orbit (`88.8%` phase coverage `> 60%`, with periastron directly observed in Sectors 88–89 at **`T_p = 3719.87 ± 4.18 BTJD`**), with **`e_out = 0.6256 ± 0.0056`**, **`omega = 353.15 ± 1.40 deg`**, and **`A_LTTE = 984.62 ± 10.93 s`** (**`90.1 sigma`** `>> 10 sigma`; `a_AB sin i = 1.9732 AU`, outer mass function **`f(m3) = 0.1419 M_sun`**).

The Keplerian LTTE model cuts timing RMS from **`561.0 s`** (relative to the LTTE inner reference ephemeris; `525.7 s` free-linear) to **`23.2 s`** (and **`10.57 s`, `chi2_red = 1.19`, `ΔBIC = 104,012.6`** in Skeptic 1's independent spline-template extraction) and beats a linear+quadratic ephemeris by **honest-sigma `ΔBIC = 21,381.0`** (criterion `> 20`). Gaia DR4 confirms `5480636311333638272` is both the `1.0800 d` eclipsing binary and an astrometrically perturbed triple (`RUWE = 2.66`).

## Check It Yourself

```bash
bash verify-it-yourself/run_checks.sh
```

## Compared To

- **Baseline:** Live Villanova TESS EB catalog (`https://tessebs.villanova.edu/279323859`), Mitnyan et al. 2024 (`arXiv:2402.01486`), Marcadon & Prsa 2024 (`arXiv:2403.07694`), Czavalinga et al. 2023 (`arXiv:2212.02903`, `J/A+A/670/A75`), Kostov et al. 2025 (`arXiv:2506.05631`), Borkovits et al. 2025 (`arXiv:2502.09480`), and 2025–2026 Borkovits/Rappaport/Marcadon triple catalogs.
- Absent from all published TESS hierarchical-triple and ETV catalogs under `TIC 279323859`, `UCAC4 155-008982`, and `Gaia 5480636311333638272`.

## Not Claimed

- No joint photodynamical light-curve + spectroscopic mass inversion is claimed; only the third-body LTTE orbital parameters, outer mass function `f(m3) = 0.1419 M_sun`, and Gaia DR4 on-target / `RUWE = 2.66` confirmation.

## Credits

- **Contributor:** Edd Withers (with AI assistance acknowledged).
- **Data:** Public NASA TESS SPOC 2-minute light curves via MAST, Villanova TESS Eclipsing Binary Catalog, and ESA Gaia DR3/DR4 archives.
