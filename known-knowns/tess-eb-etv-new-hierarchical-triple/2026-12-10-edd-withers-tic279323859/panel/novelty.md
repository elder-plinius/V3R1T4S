context: fresh-independent-skeptic-3-v2 (gemini-4-neon, isolated directory)

pass: true

# Skeptic 3 — Independent Novelty & Prior-Art Audit Verdict

- **Target:** `tess-eb-etv-new-hierarchical-triple`
- **System:** `TIC 279323859` = `UCAC4 155-008982` = `Gaia DR3/DR4 5480636311333638272` (`RA = 104.2454358 deg`, `Dec = -59.1611326 deg`)
- **Audit Date (UTC):** `2026-12-11T00:16:29Z` – `2026-12-11T00:23:37Z`
- **Verdict:** **`pass: true`** — Independent live queries across SIMBAD, raw LaTeX/HTML/publisher full texts of all major TESS/Gaia triple & ETV papers (2022–2026), and arXiv/Crossref/OpenAlex/EuropePMC APIs confirm that `TIC 279323859` has **never been published as a hierarchical triple or given a third-body ETV solution**. Prior literature mentions it only in general survey/EB catalogs (TESS-HERMES DR1, GALAH+ DR3, Prša et al. 2022 TESS EB catalog, Gaia DR3 Variability / Mowlavi et al. 2023 EB candidates).

---

## 1. SIMBAD TAP Coordinate, Identifier, and Reference Audit

- **Endpoint:** `https://simbad.cfa.harvard.edu/simbad/sim-tap/sync`
- **Cone search (`30"` around `104.24543583208, -59.1611326159616`):**
  - Timestamp: `2026-12-11T00:16:29Z` | HTTP `200`
  - URL: `https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?request=doQuery&lang=adql&format=json&query=SELECT+oid%2C+main_id%2C+ra%2C+dec%2C+otype%2C+otype_txt%2C+DISTANCE%28POINT%28%27ICRS%27%2C+ra%2C+dec%29%2C+POINT%28%27ICRS%27%2C+104.24543583208%2C+-59.1611326159616%29%29%2A3600+AS+dist_arcsec+FROM+basic+WHERE+CONTAINS%28POINT%28%27ICRS%27%2C+ra%2C+dec%29%2C+CIRCLE%28%27ICRS%27%2C+104.24543583208%2C+-59.1611326159616%2C+0.00833333%29%29%3D1+ORDER+BY+dist_arcsec+ASC`
  - Exact Result: `1` match — `oid = 16611733`, `main_id = "UCAC4 155-008982"`, `ra = 104.24543359532`, `dec = -59.16113363126`, `otype = "EB*"`, separation `0.0055"`.
- **All Alternate IDs (`ident` for `oidref = 16611733`):**
  - Timestamp: `2026-12-11T00:16:29Z` | HTTP `200`
  - URL: `https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?request=doQuery&lang=adql&format=json&query=SELECT+id+FROM+ident+WHERE+oidref+%3D+16611733+ORDER+BY+id`
  - Exact Result (`8` identifiers):
    1. `2MASS J06565890-5909400`
    2. `Gaia DR2 5480636311333638272`
    3. `Gaia DR3 5480636311333638272`
    4. `GALAH 181223003501159`
    5. `TIC 279323859`
    6. `UCAC4 155-008982`
    7. `WISEA J065658.82-590939.6`
    8. `WISE J065658.89-590940.0`
- **Object Types (`otypes` for `oidref = 16611733`):**
  - Timestamp: `2026-12-11T00:16:48Z` | HTTP `200`
  - URL: `https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?request=doQuery&lang=adql&format=json&query=SELECT+otype%2C+otype_txt+FROM+otypes+WHERE+oidref+%3D+16611733`
  - Exact Result: `*`, `EB*`, `MIR`, `NIR`, `Pe*`, `V*` (no multiple/triple-star flag).
- **All SIMBAD References (`has_ref JOIN ref` for `oidref = 16611733`):**
  - Timestamp: `2026-12-11T00:16:48Z` | HTTP `200`
  - URL: `https://simbad.cfa.harvard.edu/simbad/sim-tap/sync?request=doQuery&lang=adql&format=json&query=SELECT+r.bibcode%2C+r.%22year%22%2C+r.journal%2C+r.title+FROM+has_ref+h+JOIN+ref+r+ON+h.oidbibref+%3D+r.oidbib+WHERE+h.oidref+%3D+16611733`
  - Exact Result (`5` references — none are triple/ETV papers):
    - `2018MNRAS.473.2004S` (2018) — TESS-HERMES Survey DR1
    - `2021MNRAS.506..150B` (2021) — GALAH+ Survey DR3
    - `2022ApJS..258...16P` (2022) — Prša et al., TESS Eclipsing Binary Stars I
    - `2022yCat.1358....0G` (2022) — Gaia DR3 Part 4 Variability
    - `2023A&A...674A..16M` (2023) — Mowlavi et al., Gaia DR3 EB candidates
- **Villanova TESS EB Catalog Check:**
  - URL: `https://tessebs.villanova.edu/279323859` | Timestamp: `2026-12-11T00:17:57Z` | HTTP `200` (`8,125` bytes)
  - Exact Result: Standard EB entry; `0` mentions of triple or ETV.

---

## 2. Raw LaTeX / HTML / Publisher Full-Text Audit of Target Triple & ETV Papers

Every source archive (`https://arxiv.org/src/{id}`), HTML version (`https://arxiv.org/html/{id}`), and abstract (`https://arxiv.org/abs/{id}`) was downloaded live and scanned across all text/LaTeX/table/data files for `279323859`, `5480636311333638272`, `155-008982`, `06565890-5909400`, `065658.89-590940.0`, `065658.82-590939.6`, `181223003501159`, `06 56 58`, `06:56:58`, and `104.245`:

| Paper | Source / URLs | Fetch Timestamp (UTC) | HTTP Status & Bytes Scanned | Exact Result |
|---|---|---|---|---|
| **Mitnyan et al. 2024** (`arXiv:2402.01486`, TESS NCVZ ETVs) | `https://arxiv.org/abs/2402.01486`, `https://arxiv.org/src/2402.01486`, `https://arxiv.org/html/2402.01486` | `2026-12-11T00:17:24Z`–`26Z` | `200` / `200` (`215,704` B LaTeX across 3 files) / `200` (`739,524` B HTML) | **0 hits** |
| **Marcadon & Prša 2024** (`arXiv:2403.07694`, TESS FFI precision timing) | `https://arxiv.org/abs/2403.07694`, `https://arxiv.org/src/2403.07694`, `https://arxiv.org/html/2403.07694` | `2026-12-11T00:17:26Z`–`27Z` | `200` / `200` (`370,494` B LaTeX across 3 files) / `200` (`386,368` B HTML) | **0 hits** |
| **Czavalinga et al. 2023** (`arXiv:2212.02903`, `J/A+A/670/A75`, Gaia DR3 CHTs) | `https://arxiv.org/abs/2212.02903`, `https://arxiv.org/src/2212.02903`, `https://arxiv.org/html/2212.02903` | `2026-12-11T00:17:27Z` | `200` / `200` (`176,735` B LaTeX across 3 files) / `200` (`299,238` B HTML) | **0 hits** |
| **Kostov et al. 2025** (`arXiv:2506.05631`, TESS Ten Thousand EBs) | `https://arxiv.org/abs/2506.05631`, `https://arxiv.org/src/2506.05631`, `https://arxiv.org/html/2506.05631` | `2026-12-11T00:17:28Z` | `200` / `200` (`392,550` B LaTeX across 3 files) / `200` (`473,148` B HTML) | **0 hits** |
| **Borkovits et al. 2025** (`arXiv:2502.09480`, Kepler triples revisited by TESS) | `https://arxiv.org/abs/2502.09480`, `https://arxiv.org/src/2502.09480`, `https://arxiv.org/html/2502.09480` | `2026-12-11T00:17:28Z`–`31Z` | `200` / `200` (`435,923` B LaTeX across 4 files) / `200` (`1,399,503` B HTML) | **0 hits** |
| **Borkovits/Rappaport et al. 2025** (`arXiv:2510.04565`, 10 new ultracompact triply eclipsing triples) | `https://arxiv.org/abs/2510.04565`, `https://arxiv.org/src/2510.04565`, `https://arxiv.org/html/2510.04565` | `2026-12-11T00:17:31Z`–`32Z` | `200` / `200` (`273,661` B LaTeX across 3 files) / `200` (`1,182,565` B HTML) | **0 hits** |
| **Borkovits/Rappaport et al. 2026** (`arXiv:2609.25332`, TIC 366240660) | `https://arxiv.org/abs/2609.25332`, `https://arxiv.org/src/2609.25332`, `https://arxiv.org/html/2609.25332` | `2026-12-11T00:17:32Z` | `200` / `200` (`332,729` B LaTeX across 4 files) / `200` (`426,332` B HTML) | **0 hits** |
| **Borkovits/Rappaport et al. 2026** (`arXiv:2610.31200`, 8 new triply eclipsing triples) | `https://arxiv.org/abs/2610.31200`, `https://arxiv.org/src/2610.31200`, `https://arxiv.org/html/2610.31200` | `2026-12-11T00:17:32Z`–`33Z` | `200` / `200` (`285,536` B LaTeX across 3 files) / `200` (`1,157,366` B HTML) | **0 hits** |
| **Marcadon & Prša 2026** (`2026RNAAS..10..120M`, *Five New Hierarchical Triple Candidates Observed in the TESS Southern Continuous Viewing Zone*, DOI `10.3847/2515-5172/ae6b6c`) | `https://api.crossref.org/works?query=Marcadon+2026+RNAAS+triple+120&rows=3`, `https://iopscience.iop.org/article/10.3847/2515-5172/ae6b6c` | `2026-12-11T00:19:43Z`–`46Z` | `200` / `200` (`115,832` B full IOPscience HTML) | **0 hits** — exact 5 TICs in paper are `TIC 38699825`, `TIC 141685465`, `TIC 150361911`, `TIC 260161144`, `TIC 373915220` |

*Note on VizieR/VSX endpoints:* `https://vizier.cds.unistra.fr/viz-bin/asu-tsv` returned HTTP `404` ("Page unavailable — CDS" at `2026-12-11T00:17:50Z`–`54Z`), `https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync` timed out at `180s`, and `https://www.aavso.org/vsx/index.php?...` returned Cloudflare HTTP `403` (`2026-12-11T00:17:58Z`). All Czavalinga et al. 2023 (`2212.02903`) and related catalogs were instead verified directly via their full arXiv LaTeX source and HTML tables above.

---

## 3. Literature API Searches (arXiv, Crossref, OpenAlex, EuropePMC)

All 8 target identifiers (`279323859`, `TIC 279323859`, `5480636311333638272`, `UCAC4 155-008982`, `06565890-5909400`, `181223003501159`, `065658.82-590939.6`, `065658.89-590940.0`) were queried live:

- **arXiv API** (`https://export.arxiv.org/api/query?search_query=all:"<ID>"&max_results=10`, fetched `2026-12-11T00:18Z`–`00:19Z`, all HTTP `200`):
  - `279323859`: `0` hits
  - `TIC 279323859`: `0` hits
  - `5480636311333638272`: `0` hits
  - `UCAC4 155-008982`: `0` hits
  - `06565890-5909400`: `0` hits
  - `181223003501159`: `0` hits
  - `065658.82-590939.6`: `0` hits
  - `065658.89-590940.0`: `0` hits
  - Additional recent author/topic sweep (`https://export.arxiv.org/api/query?search_query=(au:Borkovits+OR+au:Marcadon+OR+au:Mitnyan+OR+au:Czavalinga+OR+au:Zasche)+AND+(abs:triple+OR+abs:"eclipse+timing"+OR+abs:ETV+OR+abs:TESS)&sortBy=submittedDate&sortOrder=descending&max_results=25`, `2026-12-11T00:23:37Z`, HTTP `200`): inspected all 25 most recent 2024–2026 papers; none target `TIC 279323859`.
- **EuropePMC API** (`https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="<ID>"&format=json&pageSize=5`, fetched `2026-12-11T00:18Z`–`00:19Z`, all HTTP `200`):
  - **0 hits** across all 8 queries (`279323859`, `TIC 279323859`, `5480636311333638272`, `UCAC4 155-008982`, `06565890-5909400`, `181223003501159`, `065658.82-590939.6`, `065658.89-590940.0`).
- **OpenAlex API** (`https://api.openalex.org/works?search="<ID>"&per-page=5`, fetched `2026-12-11T00:18Z`–`00:23:37Z`):
  - `279323859`: HTTP `200`, `0` hits
  - `TIC 279323859`: HTTP `200`, `0` hits
  - `5480636311333638272`: HTTP `200`, `0` hits
  - `UCAC4 155-008982`: HTTP `200`, `0` hits
  - `06565890-5909400`: HTTP `200`, `0` hits (`2026-12-11T00:23:31Z`)
  - `181223003501159`: HTTP `200`, `0` hits (`2026-12-11T00:23:34Z`)
  - `065658.82-590939.6`: HTTP `200`, `0` hits
  - `065658.89-590940.0`: HTTP `429` (rate-limited; covered with `0` hits in arXiv and EuropePMC)
- **Crossref API** (`https://api.crossref.org/works?query="<ID>"&rows=5`, fetched `2026-12-11T00:18Z`–`00:23:24Z`, all HTTP `200` after retry):
  - `279323859`: `0` hits
  - `5480636311333638272`: `0` hits (`2026-12-11T00:23:18Z`)
  - `06565890-5909400`: `0` hits
  - `181223003501159`: `0` hits
  - Tokenized multi-part strings (`TIC 279323859`, `UCAC4 155-008982`, `155-008982`, `065658.82-590939.6`, `065658.89-590940.0`): Crossref tokenizes spaces/hyphens/dots, returning only unrelated token matches (e.g., `10.17993/3ctic` "3C TIC", `10.1016/j.newast.2018.11.006` for other UCAC4 stars, `10.1136/bmj-2021-065658`); **0 matches** for `TIC 279323859`.

---

## Conclusion

No prior publication, catalog entry, or preprint identifies `TIC 279323859` (`UCAC4 155-008982`, `Gaia DR3/DR4 5480636311333638272`) as a hierarchical triple system or presents an ETV/LTTE third-body orbital solution. Novelty is verified: **`pass: true`**.

pass: true
