context: fresh-independent-skeptic-3 (gemini-4-neon, isolated directory)

pass: true

# Independent Novelty & Prior-Art Audit — `FRB20200511C` + `FRB20211128E`

- **Auditor:** Skeptic 3 (Independent Novelty & Prior-Art Auditor)
- **Target ID:** `chime-frb-cat2-hidden-repeater`
- **Claimed Pair:** `FRB20200511C` (`RA = 20.18779 deg`, `Dec = +51.15165 deg`, `dm_fitb = 1835.040 pc/cm^3`, `mjd_400 = 58980.74855`) and `FRB20211128E` (`RA = 20.18271 deg`, `Dec = +51.14584 deg`, `dm_fitb = 1834.864 pc/cm^3`, `mjd_400 = 59546.20230`).
- **Audit Window:** `2026-12-10T22:48:43Z` to `2026-12-10T22:52:00Z` (UTC).
- **Conclusion:** **PASS (`pass: true`).** No prior publication, catalog release, or public database links `FRB20200511C` and `FRB20211128E` as a repeating FRB pair or associates either burst with any known CHIME/FRB Catalog 1 or Catalog 2 repeater.

---

## 1. Live CHIME/FRB Catalog 2 & Catalog 1 Verification

| Source | Live URL | Fetch Timestamp (UTC) | HTTP Status | Size / SHA-256 | Exact Result |
|---|---|---|---:|---|---|
| CHIME/FRB Catalog 2 Web | `https://chime-frb.ca/catalog2` (redirected to `https://chime-frb.ca/catalogs/catalog2`) | `2026-12-10T22:48:43Z` | 200 | 318,753 bytes | Current official release is `20251231`; 0 mentions of `20200511` or `20211128` in page HTML. |
| CHIME/FRB Catalog 2 CSV | `https://assets.chime-frb.ca/catalogs/catalog2/releases/20251231/data/chimefrbcat2.csv` | `2026-12-10T22:48:47Z` | 200 | 4,057,396 bytes; SHA-256 `5108ada779d279a2547d9f9e73ae25bfdd40d8496d6ba7255ec29c6629057a48` | 5,045 rows. Both `FRB20200511C` and `FRB20211128E` present with `repeater_name = ""`, `previous_name = ""`, `sidelobe_flag = 0`, `excluded_flag = 0`, `sub_num = 0`. |
| CHIME/FRB Catalog 1 Web | `https://www.chime-frb.ca/catalog` (redirected to `https://chime-frb.ca/catalogs/catalog1`) | `2026-12-10T22:48:44Z` | 200 | 307,673 bytes | Points to official release `210806.vFINAL`; 0 mentions of `20200511` or `20211128`. |
| CHIME/FRB Catalog 1 CSV | `https://assets.chime-frb.ca/catalogs/catalog1/releases/210806.vFINAL/data/catalog1.210806.vFINAL.csv` | `2026-12-10T22:49:22Z` | 200 | 221,007 bytes; SHA-256 `affd86573fee8fe94be9d0d85e73cc787fa260b2497ccec5d9d93e1d26610ed5` | 600 rows, 18 unique repeaters. 0 name matches for `20200511` or `20211128`. |
| CHIME/FRB Repeaters Endpoint | `https://www.chime-frb.ca/repeaters` | `2026-12-10T22:48:46Z` | 404 | 70,615 bytes | Legacy path returns HTTP 404 (repeaters are distributed via Catalog 1/2 releases). |

---

## 2. Raw LaTeX/HTML Source Audit of 2025–2026 arXiv Literature

- **Discovery Queries (`2026-12-10T22:49Z`–`22:51Z`):**
  1. `https://export.arxiv.org/api/query?search_query=all%3ACHIME+AND+%28all%3Arepeater+OR+all%3Arepeating%29+AND+submittedDate%3A%5B202501010000+TO+202612312359%5D` → **63 papers**
  2. `https://export.arxiv.org/api/query?search_query=all%3ACHIME+AND+all%3A%22Catalog+2%22+AND+submittedDate%3A%5B202501010000+TO+202612312359%5D` → **17 papers**
  3. `https://export.arxiv.org/api/query?search_query=all%3A%22CHIME%2FFRB%22+AND+all%3Arepeater+AND+submittedDate%3A%5B202501010000+TO+202612312359%5D` → merged into unique set.
  - **Total unique 2025–2026 papers downloaded & scanned:** **72 / 72 (100% HTTP 200, 100% extractable LaTeX/text sources scanned)**.

- **Patterns Searched Across Every Extracted Source File (`.tex`, `.bib`, `.bbl`, `.tbl`, `.csv`, etc., handling LaTeX spacing/formatting & truncated names):**
  - Event names & dates: `20200511C`, `20211128E`, `20200511`, `20211128`, truncated `200511C`, `211128E`
  - Event IDs: `83893193`, `199832669`
  - Dispersion Measure: `1835`, `1834.8`, `1834.9`
  - Coordinates: `01:20` (and sexagesimal LaTeX variants), `20.18`, `+51:09`, `+51:08`, `51.15`, `51.14`, `0120+51`

- **Priority Papers Verified Individually:**
  1. **Cook et al. (`arXiv:2605.08410`)** — *"Discovery of 30 Repeating Fast Radio Burst Sources and Uniform Population Statistics of 80 Repeating Sources from CHIME/FRB"*
     - URL: `https://arxiv.org/e-print/2605.08410` | Fetched: `2026-12-10T22:51:13Z` | HTTP 200 | `tar`, 6 text files, 763,990 chars | **0 hits** across all patterns.
  2. **CHIME/FRB Catalog 2 (`arXiv:2601.09399`)** — *"The Second CHIME/FRB Catalog of Fast Radio Bursts"*
     - URL: `https://arxiv.org/e-print/2601.09399` | Fetched: `2026-12-10T22:51:14Z` | HTTP 200 | `tar`, 12 text files, 1,282,900 chars | **0 hits** across all patterns.
  3. **`arXiv:2611.24202`** — *"A Butterfly Collector's View of Fast Radio Bursts: Repeating Sources Go Quiet within a Few Years"*
     - URL: `https://arxiv.org/e-print/2611.24202` | Fetched: `2026-12-10T22:51:17Z` | HTTP 200 | `tar`, 6 text files, 350,964 chars | **0 hits**.
  4. **`arXiv:2611.15099`** — *"Fast Radio Burst Population Constrained by Source-Count Growth and Burst Clustering"*
     - URL: `https://arxiv.org/e-print/2611.15099` | Fetched: `2026-12-10T22:51:17Z` | HTTP 200 | `tar`, 5 text files, 341,482 chars | **0 hits**.
  5. **`arXiv:2610.18710`** — *"Evidence for Distinct One-Off and Repeating Subpopulations in CHIME/FRB Catalog 2"*
     - URL: `https://arxiv.org/e-print/2610.18710` | Fetched: `2026-12-10T22:51:18Z` | HTTP 200 | `tar`, 3 text files, 453,486 chars | **0 hits**.

- **Remaining 67 Papers (All 2025–2026 CHIME + repeater/Catalog 2 arXiv papers):**
  - **66 / 67 papers:** **0 hits** across all patterns.
  - **1 / 67 papers (`arXiv:2605.03253`, *"Utilizing Dispersion Measure of Fast Radio Bursts to Probe the Intergalactic Medium Turbulence"*):** 1 false-positive `1835` match in `ref1.bib` (`eprint = {0910.1835}`, an unrelated 2009 `astro-ph.SR` citation). **0 genuine hits.**

---

## 3. Live External API & Encyclopedia Queries (`2026-12-10T22:49Z`–`22:51Z`)

| Service | Endpoint Pattern | Terms Queried | Exact Result |
|---|---|---|---|
| **arXiv API** | `https://export.arxiv.org/api/query?search_query=all:"<TERM>"` | `FRB20200511C`, `FRB 20200511C`, `FRB20211128E`, `FRB 20211128E`, `20200511C`, `20211128E` | **0 results** for all 6 queries (HTTP 200). |
| **Crossref API** | `https://api.crossref.org/works?query=<TERM>&rows=5&mailto=[redacted-email]` | `FRB20200511C`, `FRB 20200511C`, `FRB20211128E`, `FRB 20211128E` | `FRB20200511C`: **0 results**; `FRB20211128E`: **0 results**; `FRB 20200511C` & `FRB 20211128E`: 1,373 fuzzy token matches on `"FRB"` only, **0 exact matches** in metadata. |
| **OpenAlex API** | `https://api.openalex.org/works?search="<TERM>"&per-page=10` | `FRB20200511C`, `FRB 20200511C`, `FRB20211128E`, `FRB 20211128E` | **0 results** for all 4 queries (HTTP 200). |
| **EuropePMC API** | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query="<TERM>"&format=json` | `FRB20200511C`, `FRB 20200511C`, `FRB20211128E`, `FRB 20211128E` | **0 results** for all 4 queries (HTTP 200). |
| **Wikipedia API** | `https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch="<TERM>"&format=json` | `FRB20200511C`, `FRB 20200511C`, `FRB20211128E`, `FRB 20211128E` | **0 results** for all 4 queries (HTTP 200). |

---

## 4. Cross-Match Against All Known Catalog 1 & Catalog 2 Repeaters (`<= 2 deg` and `<= 20 pc/cm^3`)

Centered on the pair mean (`RA = 20.18525 deg`, `Dec = +51.14875 deg`, `DM = 1834.95 pc/cm^3`):

- **CHIME/FRB Catalog 2 (`chimefrbcat2.csv`):**
  - Known repeaters within `2 deg` AND `20 pc/cm^3`: **0** (also **0** within `5 deg` AND `50 pc/cm^3`).
  - Nearest known repeater by angular separation: `FRB20190915D` (`sep = 6.869 deg`, `DM = 488.15 pc/cm^3`, `ΔDM = 1346.80 pc/cm^3`).
  - All Catalog 2 events within `5 deg` AND `50 pc/cm^3`: **only `FRB20200511C` and `FRB20211128E`** (both unflagged one-offs with `repeater_name = ""`).

- **CHIME/FRB Catalog 1 (`catalog1.210806.vFINAL.csv`, 18 unique repeaters):**
  - Known repeaters within `2 deg` AND `20 pc/cm^3`: **0** (also **0** events of any kind within `5 deg` AND `50 pc/cm^3`).
  - Nearest known repeater by angular separation: `FRB20180916B` (`sep = 15.324 deg`, `DM = 349.35 pc/cm^3`, `ΔDM = 1485.60 pc/cm^3`).
  - Nearest known repeater by DM: `FRB20190417A` (`sep = 45.870 deg`, `DM = 1380.08 pc/cm^3`, `ΔDM = 454.87 pc/cm^3`).

---

## Final Verdict

`pass: true` — Independent live verification of CHIME/FRB Catalogs 1 & 2, 72 raw 2025–2026 arXiv LaTeX sources (including Cook et al. `arXiv:2605.08410` and CHIME/FRB Catalog 2 `arXiv:2601.09399`), and five external bibliographic/encyclopedic APIs confirms that `FRB20200511C` + `FRB20211128E` is genuinely novel and unlinked to any known repeating FRB source.

pass: true
