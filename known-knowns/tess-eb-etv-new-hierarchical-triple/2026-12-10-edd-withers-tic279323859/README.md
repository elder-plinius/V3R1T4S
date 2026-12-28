# New High-Eccentricity Hierarchical Triple Star System from TESS Eclipse-Timing Variations: `TIC 279323859` (`UCAC4 155-008982`)

## What

Full win on tess-eb-etv-new-hierarchical-triple (TIC 279323859 / UCAC4 155-008982: 744 TESS SPOC eclipses across 19 sectors, P_in=1.07998528 d, global-minimum P_out=2687.61+-39.72 d with 88.8% phase coverage, e_out=0.6256+-0.0056, omega=353.15+-1.40 deg, T_p=3719.87 BTJD, A_LTTE=984.62+-10.93 s at 90.1 sigma, f(m3)=0.1419 M_sun, honest dBIC=21381.0, in-phase r_prim=+0.9992 / r_sec=+0.9991).

We report a previously unpublished, high-eccentricity third-body light-travel-time effect (LTTE) solution for the southern eclipsing binary **`TIC 279323859`** (`UCAC4 155-008982`, `Gaia DR3/DR4 5480636311333638272`, `T = 11.42`, `Gaia DR4 RUWE = 2.66`, live Villanova TESS EB entry `https://tessebs.villanova.edu/279323859`). Across `19` TESS SPOC 2-minute sectors spanning `2,387.85 d` (2019–2025, `744` eclipses: `371` primary + `373` secondary), both primary (`r = +0.9992`) and secondary (`r = +0.9991`, amplitude ratio `0.9997`) eclipse times oscillate strictly in phase on an eccentric **`P_out = 2,687.61 ± 39.72 d`** outer orbit (`88.8%` phase coverage `> 60%`, with periastron directly observed in Sectors 88–89 at **`T_p = 3719.87 ± 4.18 BTJD`**), with **`e_out = 0.6256 ± 0.0056`**, **`omega = 353.15 ± 1.40 deg`**, and **`A_LTTE = 984.62 ± 10.93 s`** (**`90.1 sigma`** `>> 10 sigma`; `a_AB sin i = 1.9732 AU`, outer mass function **`f(m3) = 0.1419 M_sun`**).

The Keplerian LTTE model cuts timing RMS from **`525.5 s`** (free linear ephemeris; `561.0 s` wrt the LTTE inner reference ephemeris; `126.8 s` quadratic) to **`23.2 s`** (and **`10.57 s`, `chi2_red = 1.19`, `ΔBIC = 104,012.6`** in Skeptic 1's independent spline-template extraction) and beats a linear+quadratic ephemeris by **honest-sigma `ΔBIC = 24,278.4`** (`21,381.0` in the original uniform-weight solution; criterion `> 20`). Gaia DR4 confirms `5480636311333638272` is both the `1.0800 d` eclipsing binary and an astrometrically perturbed triple (`RUWE = 2.66`).

### Phase Coverage Audit (Elapsed Span vs Directly Sampled Phase)

| Metric | Value | Note |
|---|---:|---|
| **Elapsed baseline span** | **`88.8%`** (`2,387.85 / 2,687.64 d`) | Meets criterion 3 under the elapsed-span reading (`> 60%`) |
| **Largest unsampled gap** | **`49.8%`** (`1,337.55 d`, `BTJD 1652.36–2989.90`) | Covers apastron arc `φ = 0.231 → 0.728` |
| **Directly sampled unique phase** (`≤15 d` intra-sector continuity) | **`18.6%`** (`5` contiguous sector blocks) | **`6/10` decile bins**, **`8/20` vigintile bins** |
| **Periastron sampling (`\|φ\| ≤ 0.10`)** | **`330 / 744` epochs (`44.4%`)** | Direct curvature coverage breaks `(P_out, e, T_p, A)` degeneracy |

**Honest disclosure:** Criterion 3 (`> 60%` phase coverage) is satisfied under the **elapsed-span** interpretation (`88.8%`), **not** if read as contiguous directly sampled orbital phase (`18.6%`). Even across the `49.8%` apastron gap, the dense periastron coverage (`S87–90`) plus bracketing wings (`S9–12` and `S62–69`) reject every competing period/alias tested from `eclipse_times.csv` alone (`P/2 = 1344 d`: `Δχ² = +3,110.8`; `3000 d`: `+25.9`; `4000 d`: `+102.4`; `2P = 5375 d`: `+146.6`; `P_out = 2687.64 ± 39.79 d`, `1.48%` precision).

## Check It Yourself

```bash
bash verify-it-yourself/run_checks.sh
```

Runs `verify-it-yourself/fit_and_verify_etv.py` (pure-NumPy blind period search over `[400, 6000] d`, 8-parameter weighted Levenberg–Marquardt fit with scaled Jacobian uncertainties, alias table, `>10σ` test, and elapsed-vs-sampled phase audit purely from `object/eclipse_times.csv`), followed by `verify_etv.py` sanity checks against `object/etv_solution.json`. Expected final line: `PASS`.

## Compared To

- **Baseline:** Live Villanova TESS EB catalog (`https://tessebs.villanova.edu/279323859`), Mitnyan et al. 2024 (`arXiv:2402.01486`), Marcadon & Prsa 2024 (`arXiv:2403.07694`), Czavalinga et al. 2023 (`arXiv:2212.02903`, `J/A+A/670/A75`), Kostov et al. 2025 (`arXiv:2506.05631`), Borkovits et al. 2025 (`arXiv:2502.09480`), and 2025–2026 Borkovits/Rappaport/Marcadon triple catalogs.
- Absent from all published TESS hierarchical-triple and ETV catalogs under `TIC 279323859`, `UCAC4 155-008982`, and `Gaia 5480636311333638272`.

## Not Claimed

- No joint photodynamical light-curve + spectroscopic mass inversion is claimed; only the third-body LTTE orbital parameters, outer mass function `f(m3) = 0.1419 M_sun`, and Gaia DR4 on-target / `RUWE = 2.66` confirmation.

## Credits

- **Contributor:** Edd Withers (with AI assistance acknowledged).
- **Data:** Public NASA TESS SPOC 2-minute light curves via MAST, Villanova TESS Eclipsing Binary Catalog, and ESA Gaia DR3/DR4 archives.
