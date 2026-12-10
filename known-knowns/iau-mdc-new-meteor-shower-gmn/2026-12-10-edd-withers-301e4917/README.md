# Unlisted Recurring October–November South-Polar Meteor Shower (`2026-12-10-edd-withers-301e4917`)

## What

An unlisted recurring Southern-Hemisphere meteor shower active 26 October to 2 November (median solar longitude 216.75 deg, 3D mean radiant RA 132.39 deg, Dec -85.58 deg, Vg 17.48 km/s; median orbit q=0.9799 AU, e=0.6361, i=25.76 deg, peri=344.97 deg, node=36.75 deg) is present in public Global Meteor Network trajectories with 29 verified 2026 members (all D_SH < 0.10, 82 stations across AU/NZ/ZA; 46 in the full SCP-wrapping 2026 ON window at 6.73 sigma Li & Ma and 61 in 2024 at 6.56 sigma with D_SH(2024, 2026) = 0.0151), separated from every entry in live IAU MDC streamfulldata2026.txt (nearest EVO #00857 at D_SH = 0.2592; nearest within +-5 deg solar longitude OLV #00779 at 47.11 deg) and absent from eMeteorNews, CBETs, CAMS, IMO/WGN, arXiv, and NASA ADS through 2026-12-09.

## Check it yourself

From this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

- **Expected last line:** `PASS`
- **Runtime:** `< 1 second` (pure Python 3 standard library, offline-verifiable on the saved 29-member CSV and summary; raw GMN 2026/2024 and live IAU MDC reproduction instructions are in `RUN_IT_YOURSELF.md`).

## Compared to

- **Table:** IAU Meteor Data Center — All Meteor Showers (`streamfulldata2026.txt`, `2,199` rows / `947` showers)
- **URL:** `https://www.ta3.sk/IAUC22DB/MDC2022/Etc/streamfulldata2026.txt`
- **Fetched UTC:** `2026-12-10T19:09:45Z` (`Last-Modified: 2026-11-23T07:59:39Z`, `SHA-256: 357f68af11189a4a239554831f746d4933efee7f828a4cf12e79a34594144785`)
- **Compared values:** `0 / 2,000` MDC orbital solutions have `D_SH < 0.20` (closest is `#00857 EVO` eta-Volantids at `D_SH = 0.2592`, `LoS = 197.9 deg` vs `216.75 deg`, `Dec = -74.3 deg` vs `-85.58 deg`, `Vg = 19.9` vs `17.48 km/s`); `0 / 69` entries within `+-5 deg` solar longitude are within `5 deg` radiant (closest `#00779 OLV` at `47.48 deg` (3D mean radiant; `47.11 deg` from scalar median)).

## Not claimed

- **Not submitted to IAU MDC or GMN:** per V3R1T4S kit rules (`iau-mdc-new-meteor-shower-gmn.md`), this package claims only the verified saved cluster and does not contact MDC/GMN.
- **Relationship to `EVO #00857`:** `EVO` shares similar `q, e, omega` (giving Drummond `D_D = 0.0886`), though cleanly separated in node (`18.85 deg` / ~19 days), declination (`11.21 deg`), velocity (`2.4 km/s`), and Southworth-Hawkins distance (`D_SH = 0.2592 >= 0.20`). Any astronomical follow-up should test dynamical kinship with `EVO`.
- **Oct 31 4-hour spike:** Skeptic 2 showed that clear New Zealand skies on 2026-10-31 amplified that night's raw count; the confirmed physical signal is the multi-night recurring shower (`26 Oct – 2 Nov`, `>6 sigma` in both 2024 and 2026 after full Southern-Hemisphere and SCP exposure normalisation).
- **2025 quiet off-year:** In-memory streaming of `traj_summary_yearly_2025.txt` (`966,072` rows) showed `6` meteors in the 5-deg ON window vs `3.98` expected (`1.01 sigma`, `5` with `D_SH < 0.10`), indicating non-uniform / filamentary annual strength across 2024 (`6.56 sigma`), 2025 (`1.01 sigma`), and 2026 (`6.73 sigma`).
- **Why 29 members in CSV vs 46 in Skeptic 2's full ON window:** `object/cluster_2026_members.csv` preserves the exact 29-member object frozen prior to the three-skeptic panel (initial RA-window extraction); Skeptic 2 showed that removing the RA-box wrap near the South Celestial Pole recovers 46 total `D_SH < 0.10` meteors (`30` with `>=3` stations).
- **Parent body:** Apollo NEO `417634 (2006 XG1)` lies at `D_SH = 0.1056` and is noted for context only, not claimed as a dynamically integrated parent body.

## Credits

- **Author / Operator:** Edd Withers (with AI assistance acknowledged — search, analysis, and three-skeptic independent panel run on `gemini-4-neon`).
- **Data & Catalogues:** Global Meteor Network (`https://globalmeteornetwork.org/data/traj_summary_data/`), IAU Meteor Data Center (`https://www.ta3.sk/IAUC22DB/MDC2022/`), NASA/JPL Small-Body Database (`https://ssd-api.jpl.nasa.gov/`).
- **Methods cited:** Southworth & Hawkins (1963), Drummond (1981), Li & Ma (1983, ApJ 272, 317).
