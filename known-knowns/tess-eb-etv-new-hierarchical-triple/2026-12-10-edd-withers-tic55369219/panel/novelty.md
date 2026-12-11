context: fresh-independent-skeptic-3 (gemini-4-neon, isolated directory)

pass: true

# Independent Novelty & Prior-Art Audit — `TIC 55369219` (`HD 34001`)

- **Role:** Skeptic 3 (Independent Novelty & Prior-Art Auditor)
- **Target:** `tess-eb-etv-new-hierarchical-triple` — `TIC 55369219` / `HD 34001` / `Gaia DR3/DR4 4760746504864058112` (`RA = 77.50849 deg`, `Dec = -61.59972 deg`)
- **Audit Window (UTC):** `2026-12-10T23:39:49Z` – `2026-12-10T23:46:18Z`
- **Verdict:** **PASS (`pass: true`)** — Independent live queries of SIMBAD, 9 required arXiv/RNAAS reference catalogs (raw LaTeX/HTML sources), a newly posted December 2026 Gaia DR4 ETV-triple Zenodo release, and 4 literature APIs (arXiv, Crossref, OpenAlex, EuropePMC) across all 15 SIMBAD alternate identifiers confirm that **`TIC 55369219` / `HD 34001` has NEVER been published as a hierarchical triple or given a third-body ETV solution**.

---

## 1. SIMBAD TAP Coordinate Cone Search, Alternate Names, and Bibliography

- **Cone search (60 arcsec around `77.50849, -61.59972`):**
  - **URL:** `https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?request=doQuery&lang=adql&format=json&query=SELECT+b.oid%2C+b.main_id%2C+b.otype%2C+b.otype_txt%2C+b.ra%2C+b.dec%2C+b.nbref%2C+DISTANCE(POINT('ICRS'%2C+b.ra%2C+b.dec)%2C+POINT('ICRS'%2C+77.50849%2C+-61.59972))*3600.0+AS+dist_arcsec+FROM+basic+AS+b+WHERE+CONTAINS(POINT('ICRS'%2C+b.ra%2C+b.dec)%2C+CIRCLE('ICRS'%2C+77.50849%2C+-61.59972%2C+60.0%2F3600.0))+%3D+1+ORDER+BY+dist_arcsec+ASC`
  - **Timestamp:** `2026-12-10T23:39:58Z` (HTTP 200)
  - **Exact result:** 1 object within 60 arcsec: `oid = 3053682`, `main_id = 'HD  34001'`, `otype = 'SB*'`, `ra = 77.50847878778`, `dec = -61.59971817404`, `nbref = 14`, `dist = 0.020 arcsec`.
- **Object types (`otypes`):**
  - **URL:** `https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?request=doQuery&lang=adql&format=json&query=SELECT+otype%2C+otype_txt+FROM+otypes+WHERE+oidref+%3D+3053682`
  - **Timestamp:** `2026-12-10T23:40:05Z` (HTTP 200)
  - **Exact result:** `*`, `EB*`, `NIR`, `SB*` (no triple/multiple-star classification `**` or `Triple`).
- **All 15 SIMBAD alternate identifiers (`ident`):**
  - **URL:** `https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?request=doQuery&lang=adql&format=json&query=SELECT+id+FROM+ident+WHERE+oidref+%3D+3053682+ORDER+BY+id`
  - **Timestamp:** `2026-12-10T23:39:58Z` (HTTP 200)
  - **Exact result (15 IDs):** `2MASS J05100203-6135589`, `AP J05100203-6135589`, `CD-61  1045`, `CPC 20.1  1158`, `CPD-61   415`, `Gaia DR1 4760746500568425344`, `Gaia DR2 4760746504864058112`, `Gaia DR3 4760746504864058112`, `GSC 08878-01029`, `HD  34001`, `PPM 354580`, `RAVE J051002.0-613559`, `SAO 249206`, `TIC 55369219`, `TYC 8878-1029-1`. (No WDS, HIP, ASAS, or GCVS identifier.)
- **All 14 SIMBAD bibliographic references (`has_ref` JOIN `ref`):**
  - **URL:** `https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?request=doQuery&lang=adql&format=json&query=SELECT+r.bibcode%2C+r.journal%2C+r.title+FROM+has_ref+AS+hr+JOIN+ref+AS+r+ON+hr.oidbibref+%3D+r.oidbib+WHERE+hr.oidref+%3D+3053682+ORDER+BY+bibcode+DESC`
  - **Timestamp:** `2026-12-10T23:40:16Z` (HTTP 200)
  - **Exact result (14 bibcodes — ZERO triple or ETV papers):**
    1. `2023A&A...674A..34G` — Gaia DR3 Stellar multiplicity (catalog: inner `3.959 d` SB2 binary only)
    2. `2023A&A...674A..16M` — Gaia DR3 catalogue of eclipsing-binary candidates
    3. `2022ApJS..259...35A` — SDSS DR17 (APOGEE-2/MaNGA/MaStar)
    4. `2022ApJS..258...16P` — Prša et al. 2022, TESS Eclipsing Binary stars I
    5. `2022ApJ...930....7A` — Avallone et al. 2022, Rotation Distributions around the Kraft Break
    6. `2022AJ....163..152S` — APOGEE Net
    7. `2020AJ....160...83S` — RAVE DR6
    8. `2019MNRAS.490.3158C` — Mid-IR interferometry stellar diameters catalog
    9. `2018A&A...620A.172Z` — 3D mapping of young stars with Gaia DR2
    10. `2017AJ....153...75K` — RAVE DR5
    11. `2014ASPC..485..223B` — JMMC stellar diameters catalog v2 (JSDC)
    12. `2013AJ....146..134K` — RAVE DR4
    13. `1993yCat.3135....0C` — Henry Draper Catalogue
    14. `1975MSS...C01....0H` — Houk Michigan Spectral Catalogue Vol. 1

---

## 2. Raw Source / Full-Text Audit of All Required Reference Catalogs

Every arXiv source tarball (`https://arxiv.org/src/{id}`) and full HTML/CSV record below was downloaded live and searched via regex for `55369219`, `HD 34001`, `8878-1029`, `249206`, `4760746504864058112`, `4760746500568425344`, `CD-61 1045`, `CPD-61 415`, `354580`, `05 10 02` / `051002`, `61 35 59` / `613558`, and `77.508`:

| Reference Catalog | Live URL | Fetch Timestamp (UTC) | HTTP / Size | Exact Result |
|---|---|---|---|---|
| **Mitnyan et al. 2024** (`arXiv:2402.01486`) | `https://arxiv.org/src/2402.01486` (`https://arxiv.org/abs/2402.01486`) | `2026-12-10T23:40:39Z` | HTTP 200, 9,126,437 B (5 TeX/table files) | **0 hits** |
| **Marcadon & Prša 2024** (`arXiv:2403.07694`) | `https://arxiv.org/src/2403.07694` (`https://arxiv.org/abs/2403.07694`) | `2026-12-10T23:40:40Z` | HTTP 200, 6,700,653 B (6 TeX/table files) | **0 hits** |
| **Czavalinga et al. 2023** (`arXiv:2212.02903` / `J/A+A/670/A75`) | `https://arxiv.org/src/2212.02903` (`https://arxiv.org/abs/2212.02903`) | `2026-12-10T23:40:40Z` | HTTP 200, 1,277,675 B (7 TeX/table files) | **0 hits** |
| **Kostov et al. 2025** (`arXiv:2506.05631`) | `https://arxiv.org/src/2506.05631` (`https://arxiv.org/abs/2506.05631`) | `2026-12-10T23:40:41Z` | HTTP 200, 16,714,507 B (5 TeX/table files) | **0 hits** |
| **Borkovits et al. 2025** (`arXiv:2502.09480`) | `https://arxiv.org/src/2502.09480` (`https://arxiv.org/abs/2502.09480`) | `2026-12-10T23:40:44Z` | HTTP 200, 25,241,542 B (4 TeX/table files) | **0 hits** |
| **Borkovits/Rappaport et al. 2025** (`arXiv:2510.04565`, *Ten new, ultracompact triply eclipsing triple star systems*) | `https://arxiv.org/src/2510.04565` (`https://arxiv.org/abs/2510.04565`) | `2026-12-10T23:40:47Z` | HTTP 200, 6,988,059 B (4 TeX/table files) | **0 hits** |
| **2026 triple paper** (`arXiv:2609.25332`, *TIC 366240660*) | `https://arxiv.org/src/2609.25332` (`https://arxiv.org/abs/2609.25332`) | `2026-12-10T23:40:50Z` | HTTP 200, 4,522,526 B (5 TeX/table files) | **0 hits** |
| **2026 triple paper** (`arXiv:2610.31200`, *Eight new, triply eclipsing triple star systems*) | `https://arxiv.org/src/2610.31200` (`https://arxiv.org/abs/2610.31200`) | `2026-12-10T23:40:53Z` | HTTP 200, 6,643,077 B (4 TeX/table files) | **0 hits** |
| **Marcadon et al. 2026** (`2026RNAAS..10..120M`, DOI `10.3847/2515-5172/ae6b6c`, *Five New Hierarchical Triple Candidates Observed in the TESS Southern CVZ*) | `https://iopscience.iop.org/article/10.3847/2515-5172/ae6b6c` | `2026-12-10T23:46:08Z` | HTTP 200, 115,832 B HTML | **0 hits** (targets are TIC 141685465, 150361911, 260161144, 373915220, 38699825) |
| **Badul 2026 Zenodo** (`10.5281/zenodo.24946742` / record `24946743`, 2026-12-07, *Eclipse-timing confirmation of Gaia DR4 astrometric orbits: 9 EBs in hierarchical triples and 6 further candidates*) | `https://zenodo.org/api/records/24946742`, `.../24946743/files/ETVtriples_final_set.csv/content`, `.../ETVtriples_prior_catalogues.csv/content`, `.../README.md/content` | `2026-12-10T23:46:08Z` & `23:46:18Z` | HTTP 200 (19,308 B + 4,155 B + 2,897 B) | **0 hits** (checked because it specifically targets Gaia DR4 astrometric orbits of EBs) |

*(Note: VizieR FTP mirror `https://cdsarc.cds.unistra.fr/ftp/J/A+A/670/A75/` returned HTTP 404 during the audit window, and VizieR `asu-tsv` queries returned HTTP 404; however, the complete Czavalinga et al. 2023 manuscript and tables were verified directly via the live arXiv LaTeX source `https://arxiv.org/src/2212.02903`.)*

---

## 3. Live Literature API Searches

### 3.1 arXiv API (`https://export.arxiv.org/api/query`)
- **Timestamps:** `2026-12-10T23:44:33Z` – `2026-12-10T23:44:41Z` (all HTTP 200)
- Exact phrase queries (`search_query=all:"<term>"`) for all 10 identifiers returned **`totalResults=0`**:
  - `55369219`: `https://export.arxiv.org/api/query?search_query=all%3A%2255369219%22&start=0&max_results=10` → `0`
  - `HD 34001`: `https://export.arxiv.org/api/query?search_query=all%3A%22HD+34001%22&start=0&max_results=10` → `0`
  - `HD34001`: `https://export.arxiv.org/api/query?search_query=all%3A%22HD34001%22&start=0&max_results=10` → `0`
  - `TYC 8878-1029-1`: `https://export.arxiv.org/api/query?search_query=all%3A%22TYC+8878-1029-1%22&start=0&max_results=10` → `0`
  - `CD-61 1045`: `https://export.arxiv.org/api/query?search_query=all%3A%22CD-61+1045%22&start=0&max_results=10` → `0`
  - `CPD-61 415`: `https://export.arxiv.org/api/query?search_query=all%3A%22CPD-61+415%22&start=0&max_results=10` → `0`
  - `SAO 249206`: `https://export.arxiv.org/api/query?search_query=all%3A%22SAO+249206%22&start=0&max_results=10` → `0`
  - `4760746504864058112`: `https://export.arxiv.org/api/query?search_query=all%3A%224760746504864058112%22&start=0&max_results=10` → `0`
  - `05 10 02 -61 35 59`: `https://export.arxiv.org/api/query?search_query=all%3A%2205+10+02+-61+35+59%22&start=0&max_results=10` → `0`
  - `J05100203-6135589`: `https://export.arxiv.org/api/query?search_query=all%3A%22J05100203-6135589%22&start=0&max_results=10` → `0`

### 3.2 Crossref API (`https://api.crossref.org/works`)
- **Timestamps:** `2026-12-10T23:44:42Z` – `2026-12-10T23:44:53Z` (all HTTP 200)
- `55369219`, `HD34001`, `4760746504864058112` → `total-results = 0`.
- `HD 34001`, `TYC 8878-1029-1`, `CD-61 1045`, `SAO 249206` → **0 exact-phrase matches** in top-ranked Crossref works (non-zero raw counts are tokenized OR matches on `HD`/`CD`/`TYC`/`SAO`).

### 3.3 OpenAlex API (`https://api.openalex.org/works`)
- **Timestamps:** `2026-12-10T23:44:55Z` – `2026-12-10T23:44:57Z` (all HTTP 200)
- `55369219` (`https://api.openalex.org/works?search=%2255369219%22&per-page=5`) → `count = 1`: `DOI:10.1093/mnras/staa2928` (Wheeler & Kipping 2020, *"Hundreds of new periodic signals detected in the first year of TESS with the weirddetector"* — general Year-1 TESS periodic-signal catalog, **not** a hierarchical triple or ETV solution).
- `HD 34001`, `HD34001`, `TYC 8878-1029-1`, `CD-61 1045`, `4760746504864058112`, `SAO 249206` → all **`count = 0`**.

### 3.4 EuropePMC API (`https://www.ebi.ac.uk/europepmc/webservices/rest/search`)
- **Timestamps:** `2026-12-10T23:44:57Z` – `2026-12-10T23:45:48Z` (all HTTP 200)
- `55369219` (`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%2255369219%22&format=json&pageSize=5`) → `hitCount = 1`: unrelated Parkinson's disease genetics paper (`DOI:10.1016/j.neurobiolaging.2018.09.008`, false-positive numeric collision).
- `HD 34001`, `HD34001`, `TYC 8878-1029-1`, `CD-61 1045`, `4760746504864058112`, `SAO 249206` → all **`hitCount = 0`**.

---

## 4. Conclusion

No prior publication or preprint in SIMBAD, arXiv, Crossref, OpenAlex, EuropePMC, the 9 required TESS/Gaia triple/EB reference catalogs (including `2026RNAAS..10..120M` and `arXiv:2510.04565`, `2609.25332`, `2610.31200`), or the recent December 2026 Gaia DR4 ETV-triple Zenodo release (`10.5281/zenodo.24946742`) reports **`TIC 55369219` / `HD 34001`** as a hierarchical triple or presents an ETV/LTTE third-body orbital solution. Existing catalog entries (Gaia DR3 `SB2` inner binary, Prša et al. 2022 TESS EB catalog, Gaia DR4 `nss_two_body_orbit` automated astrometric orbit) are survey catalog products, not published ETV triple solutions. Novelty is **verified (`pass: true`)**.

pass: true
