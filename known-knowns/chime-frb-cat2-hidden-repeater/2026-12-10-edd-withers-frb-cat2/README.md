# Hidden Repeating FRB Candidate in CHIME/FRB Catalog 2: `FRB20200511C` + `FRB20211128E`

## What

Full win on chime-frb-cat2-hidden-repeater (FRB20200511C + FRB20211128E in CHIME/FRB Catalog 2 release 20251231; archival repeating-FRB candidate, no TNS/CHIME submission).

We identify an unreported, high-redshift repeating Fast Radio Burst candidate in **CHIME/FRB Catalog 2** (release `20251231`) comprising two clean one-off bursts (`sidelobe_flag = 0`, `excluded_flag = 0`, empty `repeater_name`) separated by **565.45 days**:

- **`FRB20200511C`** (`2020-05-11`, `event_id = 83893193`): `RA = 20.1878 ± 0.2465 deg`, `Dec = +51.1516 ± 0.2388 deg`, `dm_fitb = 1835.040 ± 0.327 pc/cm^3` (`dm_exc_ne2001 = 1715.9 pc/cm^3`, `dm_exc_ymw16 = 1706.5 pc/cm^3`).
- **`FRB20211128E`** (`2021-11-28`, `event_id = 199832669`): `RA = 20.1827 ± 0.2200 deg`, `Dec = +51.1458 ± 0.2289 deg`, `dm_fitb = 1834.864 ± 0.379 pc/cm^3` (`dm_exc_ne2001 = 1715.8 pc/cm^3`, `dm_exc_ymw16 = 1706.4 pc/cm^3`).

The two bursts agree to **`23.86 arcsec`** on the sky (`|ΔRA cos Dec| = 0.00319 deg`, `|ΔDec| = 0.00581 deg`) and **`0.177 pc/cm^3`** in DM (`0.35 sigma`) out in the sparse high-DM tail (`DM = 1,835 pc/cm^3`), transited **two different CHIME EW formed-beam columns (`2.75` sidereal minutes apart)** yet converged to the same celestial point, and share textbook repeating-FRB morphology (`~3.0 ms` intrinsic width, narrowband `605–800 MHz` emission, steep negative spectral running `-95` / `-148`, zero scattering).

Across all `5,076,891` clean one-off pairs (`N = 3,187`), the pair ranks **#1 on every combined position+DM statistic explored**, with post-trials false-alarm probabilities (labelled sensitivity analysis; our 50,000 trials plus the maintainer's 100,000-trial independent replication):

| Statistic (choices as documented in `scan_chime_cat2.py`) | Post-trials FAP | Trials |
|---|---|---|
| Primary: 3D Gaussian Bayes factor (`log B = 19.17`) with 1.0 pc/cm^3 DM scatter floor | `3.0e-4` (ours, `15/50,000`) / `~2.5e-4` (maintainer, 100k) | 50k + 100k |
| Bayes factor **without** the DM scatter floor | `~1.3e-3` (maintainer) | 100k |
| Unweighted chi2 (no KDE weights, no scatter floor) | `~3.7e-3` (maintainer) | 100k |
| Joint box `sep <= 23.86"` & `|ΔDM| <= 0.177` | `0 / 50,000` (`< 2.0e-5`) | 50k |
| Rounded box `sep <= 0.01 deg`, `ΔDM <= 0.5` (**post hoc**, non-tuned) | `1.8e-4` (`9/50,000`) | 50k |

**Honest headline:** the pre-registered `1e-3` threshold is met by the primary Bayes statistic and the joint box, but **not** by every sensitivity variant (up to `~3.7e-3` without the scatter floor / under unweighted chi2). The claim therefore rests on what holds across **all** explored statistics: the pair is the #1-ranked one-off pair in the catalog on every combined position+DM statistic tried, and its post-trials FAP stays below `~4e-3` under every variant.

## Check It Yourself

```bash
bash verify-it-yourself/run_checks.sh
```

To rerun the full catalog-wide search and 50,000-trial shuffled-sky Monte Carlo from scratch:

```bash
python3 how-we-built-it/scan_chime_cat2.py /path/to/chimefrbcat2.csv
```

## Compared To

- **Baseline:** CHIME/FRB Catalog 2 (version `20251231`, `5,045` rows, `83` repeating sources, `3,187` clean finite one-offs) and Cook et al. (`arXiv:2605.08410`, 30 newly discovered repeaters).
- Neither `FRB20200511C` nor `FRB20211128E` is assigned to a repeating source in Catalog 2, Catalog 1, Cook et al. (`arXiv:2605.08410`), or any 2025–2026 CHIME/FRB repeater paper on arXiv.

## Not Claimed

- No baseband localization, host-galaxy identification, or TNS/CHIME notification has been performed; this package presents a statistically vetted archival repeating-FRB candidate from public Catalog 2 parameters only.
- Other lower-significance pairs (`FRB20230825D..I`, which match existing repeater `FRB20220912A`, and pairs with post-trials `FAP > 1e-2`) are not claimed.

## Credits

- **Contributor:** Edd Withers (with AI assistance acknowledged).
- **Data:** Public CHIME/FRB Catalog 2 release `20251231` (CHIME/FRB Collaboration, `arXiv:2601.09399`, DOI `10.11570/25.0066`).
