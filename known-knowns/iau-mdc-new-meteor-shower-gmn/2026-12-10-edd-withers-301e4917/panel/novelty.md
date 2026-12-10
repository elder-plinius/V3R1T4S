context: fresh isolated hermes chat --oneshot --ignore-rules session on gemini-4-neon (google-ai-ultra), separate working directory, given only CLAIM.md and LEAD1_PROMISING_BUNDLE.json (no scan_gmn_2026.py, no private/).

# Skeptic 3 Verdict: Adversarial Novelty & Literature Audit

- **Claim ID:** `gmn-october-south-polar-2026`
- **Target ID:** `iau-mdc-new-meteor-shower-gmn`
- **Audit Date (UTC):** 2026-12-10
- **Claimed Median Orbit (from `LEAD1_PROMISING_BUNDLE.json`):**
  `λ⊙ = 216.544°` (active `212.87°–219.78°`, burst `217.67°–217.84°` on 2026-10-31), `RA = 134.265°`, `Dec = -85.203°`, `Vg = 17.476 km/s`, `q = 0.9797 AU`, `e = 0.639`, `i = 25.9°`, `ω = 344.86°`, `Ω = 36.58°`.

---

## 1. Live IAU MDC Catalogue Verification (Updated 2026-11-23)

Live queries were executed against:
- `https://www.ta3.sk/IAUC22DB/MDC2022/Roje/roje_lista.php` (947 showers: 172 established, 775 working; updated AD 2026 Nov 23)
- `https://www.ta3.sk/IAUC22DB/MDC2022/Etc/streamfulldata2026.txt` (2,199 data rows; last update Nov 23, 20:00:00 UTC, 2026)
- `https://ceresiaumdc.ta3.sk/downloads/lists_shw_data/streamfulldata.json` (1,079 shower entries)
- `https://ceresiaumdc.ta3.sk/webpagestatus` (changelog through 2026-11-21)
- `https://ceresiaumdc.ta3.sk/listofshowers`
- `https://ceresiaumdc.ta3.sk/removed`

### 1.1 Closest Orbital Matches (`D_SH`) Across the Entire Live IAU MDC
Independent Southworth & Hawkins (1963) `D_SH` computation against every solution with orbital elements in the live IAU MDC:

1. **`EVO` (#00857, eta-Volantids, AdNo 000, Jenniskens et al. 2018):**
   - `LoS = 197.9°`, `RA = 134.6°`, `Dec = -74.3°`, `Vg = 19.9 km/s`, `q = 0.979 AU`, `e = 0.661`, `i = 29.8°`, `ω = 344.3°`, `Ω = 17.9°`
   - Independent `D_SH = 0.2558` (bundle reports `0.272`; both well above the `>= 0.20` criterion), `Δλ⊙ = 18.6°`, radiant separation `= 10.9°`.
2. **`M2025-S2` (Horologiids, AdNo 000):**
   - `LoS = 175.3°–181.3°`, `RA = 31.6°–42.9°`, `Dec = -65.9° to -66.9°`, `Vg = 20.6–22.1 km/s`
   - `D_SH = 0.3543–0.3628`, `Δλ⊙ = 35.2°–41.2°`, radiant separation `= 24.6°–24.7°`.
3. **`BIN` (#00195, beta-Indids):** `D_SH = 0.3728`, `Δλ⊙ = 51.0°`, radiant sep `= 42.4°`.
4. **`OEC` (#01172, October epsilon-Carinids):** `LoS = 200.9°–201.0°`, `RA = 110.7°–114.2°`, `Dec = -60.4° to -62.4°`, `Vg = 28.7–28.9 km/s`, `D_SH = 0.4163–0.4253`, `Δλ⊙ = 15.5°–15.6°`, radiant sep `= 23.1°–25.3°`.
5. **`CRN` (#00842, A-Carinids):** `LoS = 198.0°–201.0°`, `RA = 100.9°–103.2°`, `Dec = -55.4° to -57.0°`, `Vg = 30.1–31.5 km/s`, `D_SH = 0.4679–0.4919`.

### 1.2 Closest Radiant Matches Within `|Δλ⊙| <= 10°` (Including Orbit-Less Entries)
Checking ALL entries in `streamfulldata.json` (including radar/visual solutions without orbital elements):
- Within `|Δλ⊙| <= 5°`: closest entry is **`OLV` (#00779, October lambda-Velids)** at `LoS = 221.0°`, `RA = 132.8°`, `Dec = -38.1°`, `Vg = 33.9 km/s` — **47.1° away**.
- Within `|Δλ⊙| <= 10°`: closest entry is **`DOR` (#00238, alpha-Doradids, orbit-less)** at `LoS = 208.7°`, `RA = 69.56°`, `Dec = -55.85°`, `Vg = 16.58 km/s` — **32.4° away** (`Δλ⊙ = 7.8°`).
- Within `|Δλ⊙| <= 30°` and `Dec <= -65°`: the ONLY entry in the entire IAU MDC is **`EVO` (#00857, eta-Volantids)** (`Δλ⊙ = 18.6°`, `sep = 10.9°`).

### 1.3 Audit of All Recent 2024–2026 IAU MDC Working-List Additions (`M2024-*`, `M2025-*`, `M2026-*`)
All 43 solutions across `M2024-H1` through `M2026-W1` were inspected programmatically. None covers this stream or radiant. Specifically, the late-October / November and southern-polar additions are:
- **`M2026-U1`** (submitted 2026-10-30): `LoS = 200.3°`, `RA = 354.4°`, `Dec = +3.2°`, `Vg = 14.3 km/s` (Pisces; published on eMetN 2026-12-07).
- **`M2026-V1`** (submitted 2026-11-10; `https://www.ta3.sk/IAUC22DB/MDC2022/Roje/pojedynczy_obiekt.php?lporz=02651&kodstrumienia=01262`): `LoS = 222.0°`, `RA = 227.5°`, `Dec = +79.3°`, `Vg = 33.8 km/s` (north polar, opposite hemisphere).
- **`M2026-W1`** (submitted 2026-11-21; `https://www.ta3.sk/IAUC22DB/MDC2022/Roje/pojedynczy_obiekt.php?lporz=02652&kodstrumienia=01263`): `LoS = 226.1°`, `RA = 217.6°`, `Dec = +75.0°`, `Vg = 35.2 km/s` (north polar, opposite hemisphere).
- **`M2025-K1`** (`xi-Octantids`, CBET 5559): `LoS = 62.3°` (May 22–24, 2025), `RA = 349.1°`, `Dec = -79.8°`, `Vg = 40.6 km/s` (different season by 154° and different speed).
- **`M2025-U1`** (`October gamma-Piscids`): `LoS = 209.6°`, `RA = 359.1°`, `Dec = +11.4°`, `Vg = 14.3 km/s` (northern equatorial).
- **`M2025-V1`** (reassigned to `M2023-U2`, `October epsilon-Monocerotids`): `LoS = 220.1°`, `RA = 99.5°`, `Dec = +7.0°`, `Vg = 62.3 km/s`.
- **`M2024-U1`** (`theta-Lyrids`, CBET 5470; `https://www.ta3.sk/IAUC22DB/MDC2022/Roje/pojedynczy_obiekt.php?lporz=01716&kodstrumienia=01227`): `LoS = 213.6°`, `RA = 288.9°`, `Dec = +37.0°`, `Vg = 13.1 km/s` (northern hemisphere).

---

## 2. Literature & Alert-Channel Audit (eMeteorNews, WGN/IMO, CAMS, arXiv, NASA ADS, CBETs)

### 2.1 eMeteorNews (`emeteornews.net`, Oct–Dec 2026 + 2024–2026 archive)
Checked:
- Live homepage: `https://www.emeteornews.net/`
- Monthly archives: `https://www.emeteornews.net/2026/10/`, `https://www.emeteornews.net/2026/11/`, `https://www.emeteornews.net/2026/11/page/2/`, `https://www.emeteornews.net/2026/12/`, `https://www.emeteornews.net/2026/12/page/2/`
- Live WordPress REST API listing all 33 posts published from `2026-10-02` through `2026-12-09`: `https://www.emeteornews.net/wp-json/wp/v2/posts?per_page=40`
- Specific southern-shower articles checked:
  - `https://www.emeteornews.net/2026/03/28/delta-chamaeleontids-dch107-confirmed/` — **`DCH #107` (delta-Chamaeleontids)** is active **Feb 19–25** (`λ⊙ ≈ 334.5°`, `RA = 3.9°`, `Dec = -87.1°`, `Vg = 40.8 km/s`); completely unrelated.
  - `https://www.emeteornews.net/2025/12/06/a-carinids-842crn-outburst-in-2025/` — **`CRN #842` (A-Carinids)** and **`OEC #1172`** peak Oct 13–14 (`λ⊙ ≈ 200°–201°`, `Dec ≈ -55° to -62°`, `Vg ≈ 29–32 km/s`); completely unrelated.
  - `https://www.emeteornews.net/2026/02/26/2025-outburst-of-the-volantids-vol758/` — **`VOL #758` (Volantids, merged with `KVO #787`)** peaks Dec 28–Jan 4 (`λ⊙ ≈ 280°`, `RA = 125.4°`, `Dec = -72.0°`, `Vg = 30.3 km/s`); completely unrelated.
  - `https://www.emeteornews.net/2025/07/04/new-meteor-shower-in-octans/` — **`M2025-K1` (xi-Octantids)** peaks May 22–24 (`λ⊙ = 62.3°`, `Vg = 40.6 km/s`); completely unrelated.
  - `https://www.emeteornews.net/2026/12/07/a-short-outburst-of-a-new-slow-meteor-shower-in-pisces-on-2026-october-13-14/` — **`M2026-U1`** in Pisces; unrelated.
  - `https://www.emeteornews.net/2026/10/28/new-meteor-shower-in-cetus-m2026-r1/` (`M2026-R1`), `https://www.emeteornews.net/2026/10/28/new-meteor-shower-in-camelopardalis-m2026-s1/` (`M2026-S1`), `https://www.emeteornews.net/2026/03/28/new-meteor-shower-in-dorado-m2026-e1/` (`M2026-E1`, Feb 17–22, `Dec = -54.8°`).
- **Result:** No eMeteorNews post in 2024–2026 reports any late-October / early-November southern-polar shower.

### 2.2 CBETs (`cbat.eps.harvard.edu`)
Checked:
- `http://www.cbat.eps.harvard.edu/cbet/RecentCBETs` (complete index through **CBET 5791, 2026-12-09**).
- Meteor-related CBETs in Oct–Dec 2026: `CBET 5758` (2026-10-16, A-Carinid outburst), `CBET 5765` (2026-10-21, 59 newly established showers), `CBET 5780` (2026-11-21, Leonid meteors 2026).
- **Result:** No CBET reports this shower or outburst.

### 2.3 CAMS (`cams.seti.org`), WGN / IMO (`imo.net`), arXiv, and NASA ADS
Checked:
- `https://cams.seti.org/MDC.html` (CAMS provisional showers table through `M2025-V1`)
- `https://cams.seti.org/SouthernHemisphereShowers.pdf` (Jenniskens et al. 2018, *PSS* 154, 21 — source of `EVO #857` at `λ⊙ = 197.9°`)
- `https://cams.seti.org/eMetN2026.pdf` (Jenniskens 2026 addendum on provisional showers from *Atlas of Earth's Meteor Showers*, 2023)
- `https://www.imo.net/files/meteor-shower/cal2026.pdf` (2026 IMO Meteor Shower Calendar) and IMO/WGN 2024–2026 searches
- `https://arxiv.org/abs/2608.17589` (Vierinen et al. 2026, PANSY Antarctic meteor radar catalogue — its new southern candidate is at `λ⊙ = 110°`, `Vg = 48.7 km/s`, unrelated)
- `https://arxiv.org/html/2612.05655v1` (Abe et al. 2026, 2024 Phoenicids from 289P/Blanpain, `λ⊙ = 227.4°`, `Dec = -5.4°`, unrelated)
- `https://www.aanda.org/articles/aa/full_html/2025/07/aa54647-25/aa54647-25.html` (Jopek et al. 2025, misclassified MDC showers, including `DCH #107` and `DME #130`)
- NASA ADS (`ui.adsabs.harvard.edu`) searches for `Octantids`, `Chamaeleontids`, `Mensids`, `Volantids`, `eta-Volantids`, `2006 XG1`, `417634`.
- **Result:** Zero prior reports of a late-October / early-November southern-polar meteor shower at `λ⊙ ~ 210°–222°`, `Dec ~ -78° to -90°`, `Vg ~ 14–21 km/s`.

### 2.4 Parent-Body Literature Check: `(417634) 2006 XG1` and `2019 CE4`
- Live JPL SBDB query (`https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=417634`) confirms orbital elements of **`(417634) 2006 XG1`**: `q = 0.994 AU`, `e = 0.596`, `i = 20.5°`, `ω = 344.0°`, `Ω = 38.4°`, giving independent `D_SH = 0.1056` to the claimed median orbit (consistent with the bundle's `0.0996`).
- Literature check of **`(417634) 2006 XG1`**: Dumitru et al. (2017, *A&A* 607, A5, `https://www.aanda.org/articles/aa/pdf/2017/11/aa30813-17.pdf`) associated `2006 XG1` only with the **April pi-Puppids (`PPU #137`, `D_SH = 0.137`)**, which occur in April (`λ⊙ ≈ 33°`, parent 26P/Grigg-Skjellerup) — not any October/November shower. No publication links `417634 (2006 XG1)` to an Oct/Nov southern-polar stream.
- Literature check of **`2019 CE4`**: No meteor shower association found in any meteor literature.

---

## 3. Caveats to Note (Non-Falsifying)
1. **Relationship to `EVO #857` (eta-Volantids):** Although `EVO #857` is cleanly separated by `D_SH = 0.2558` (`>= 0.20`), `Δλ⊙ = 18.6°` (`> 5°`), and radiant separation `10.9°` (`> 5°`), it shares very similar `q` (`0.979` vs `0.980 AU`), `e` (`0.661` vs `0.639`), `ω` (`344.3°` vs `344.9°`), and `RA` (`134.6°` vs `134.3°`), differing primarily in ascending node (`17.9°` vs `36.6°`) and declination (`-74.3°` vs `-85.2°`). Any formal submission should explicitly discuss why this is a distinct stream rather than a late-node extension of `EVO #857`.
2. **Minor `D_SH` numeric note:** Independent SH63 calculation gives `D_SH = 0.2558` to `EVO #857` (vs `0.272` in the bundle) and `D_SH = 0.1056` to `(417634) 2006 XG1` (vs `0.0996` in the bundle); both remain comfortably on the passing side of the `D_SH >= 0.20` novelty criterion.

---

## Final Verdict

Every novelty and literature requirement in the Bank Success Criterion holds cleanly against live IAU MDC catalogues, eMeteorNews (through 2026-12-09), CBETs (through CBET 5791, 2026-12-09), CAMS, IMO/WGN, arXiv, and NASA ADS. No prior report or catalogue entry covers this late-October / early-November southern-polar meteor shower.

pass: true
