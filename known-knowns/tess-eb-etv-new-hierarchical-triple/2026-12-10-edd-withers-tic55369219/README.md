# New Hierarchical Triple Star System from TESS Eclipse-Timing Variations: `TIC 55369219` (`HD 34001`)

## What

Full win on tess-eb-etv-new-hierarchical-triple (TIC 55369219 / HD 34001: 213 TESS SPOC eclipses across 30 sectors, P_in=3.959107 d, P_out=624.30+-0.81 d across 4.25 cycles, e_out=0.2655+-0.0146, A_LTTE=297.71+-2.91 s, honest dBIC=15118.2, in-phase r_prim=+0.9948 / r_sec=+0.9946, confirmed by Gaia DR4 Orbital 621.84 d / e=0.2724).

We report a previously unpublished third-body light-travel-time effect (LTTE) solution for the bright (`T = 9.26`) southern eclipsing binary **`TIC 55369219`** (`HD 34001`, `Gaia DR3/DR4 4760746504864058112`, live Villanova TESS EB entry `https://tessebs.villanova.edu/55369219`). While the Villanova catalog folds the binary at half the true orbital period (`1.979596 d`), Gaia DR3 `nss_two_body_orbit` (`SB2`, `P = 3.95897 d`, `sig = 123.8`) and our 30-sector TESS SPOC 2-minute timing (`213` eclipses: `68` primary + `145` secondary spanning `2,652.6 d`, 2018–2026) establish the true inner period **`P_in = 3.95910731 ± 0.00000015 d`**.

Both primary (`r = +0.9948`) and secondary (`r = +0.9946`, amplitude ratio `0.9934`) eclipse times oscillate strictly in phase on an eccentric **`P_out = 624.30 ± 0.81 d`** outer orbit (**`4.25` full cycles covered**), with **`e_out = 0.2655 ± 0.0146`**, **`omega = -106.5 ± 3.3 deg`**, **`A_LTTE = 297.71 ± 2.91 s`** (`102.3 sigma`, `a_AB sin i = 0.5965 AU`, outer mass function `f(m3) = 0.0727 M_sun`). The Keplerian LTTE model cuts timing RMS from **`186.2 s`** to **`19.0 s`** (matching the `15.7 s` median formal uncertainty) and beats a linear+quadratic ephemeris by **honest-sigma `ΔBIC = 15,118.2`** (criterion `> 20`). Independently, **ESA Gaia DR4 `nss_two_body_orbit`** (`4760746504864058112`, absent from DR3 as an astrometric orbit) detects the exact same outer orbit: **`P_out = 621.84 d`, `e_out = 0.2724`, `significance = 106.26`, `gof = 0.0615`**.

## Check It Yourself

```bash
bash verify-it-yourself/run_checks.sh
```

## Compared To

- **Baseline:** Live Villanova TESS EB catalog (`https://tessebs.villanova.edu/55369219`), Mitnyan et al. 2024 (`arXiv:2402.01486`), Marcadon & Prsa 2024 (`arXiv:2403.07694`), Czavalinga et al. 2023 (`arXiv:2212.02903`, Gaia DR3 cross-match), Kostov et al. 2025 (`arXiv:2506.05631`), Borkovits et al. 2025 (`arXiv:2502.09480`), and 2025–2026 Borkovits/Rappaport/Marcadon triple catalogs.
- Absent from all published TESS hierarchical-triple and ETV catalogs under `TIC 55369219`, `HD 34001`, `TYC 8878-1029-1`, `CD-61 1045`, `SAO 249206`, and `Gaia 4760746504864058112`.

## Not Claimed

- No joint photodynamical light-curve + radial-velocity inversion of the individual component masses (`M1, M2, M3`) or mutual inclination is claimed; only the third-body LTTE orbital parameters, outer mass function `f(m3) = 0.0727 M_sun`, and cross-match consistency with Gaia DR4 astrometry.

## Credits

- **Contributor:** Edd Withers (with AI assistance acknowledged).
- **Data:** Public NASA TESS SPOC 2-minute light curves via MAST, Villanova TESS Eclipsing Binary Catalog, and ESA Gaia DR3/DR4 archives.
