# Novelty Review: A_2(8,4;3) >= 1353

context: fresh native Gemini subagent

## Claim Under Review

The claim package asserts `A_2(8,4;3) >= 1353` (equivalently `A_2(8,4;5) >= 1353` by orthogonal duality) via 1,353 binary 3x8 generator matrices in `claim/codewords.txt` (36,531 bytes, SHA-256 `1daf4850ef42ceb6daf428554af202344f83859412b4fcf272f6ce150cee6510`), reproduced byte for byte by `claim/certificate.py` (2,730 bytes, SHA-256 `a43f72a0fe6df99d50e1a107050344291afeb3452af7a7c2a8910cd3c4815487`). Running `python3 -I claim/verify_a2_843.py claim/codewords.txt 1353` and `python3 -I claim/certificate.py` locally confirmed 1,353 distinct rank-3 subspaces of `GF(2)^8`, 9,471 distinct 2-dimensional subspaces, and all 914,628 unordered pairs at subspace distance at least 4 (743,331 disjoint pairs and 171,297 pairs intersecting in a 1-space).

## 1. Primary Table and Bank Status Source

All HTTP requests below used `User-Agent: python-requests/2.31.0`, zero cookies, zero proxies, and zero retries after timeouts or HTTP errors.

### Bayreuth Subspace Codes Table (`A_2(8,4;3)` and dual `A_2(8,4;5)`)

- Live GET attempt:
  - URL: `https://subspacecodes.uni-bayreuth.de/table/2/8/4/3/`
  - UTC: `2026-12-21T21:48:09Z`
  - Result: timeout after 20 s (`URLError(TimeoutError('timed out'))`, 0 retries).
- Wayback availability API:
  - `https://archive.org/wayback/available?url=https://subspacecodes.uni-bayreuth.de/table/2/8/4/3/` at `2026-12-21T21:48:29Z`, HTTP 200, SHA-256 `a1618c58622426f4533dc6038fae6c645a1fe6759b57660de1430439db783cd0`. Closest snapshot timestamp: `20260315045032` (`2026-03-15`).
  - Dual cell HTTPS: `https://archive.org/wayback/available?url=https://subspacecodes.uni-bayreuth.de/table/2/8/4/5/` at `2026-12-21T21:48:36Z`, HTTP 200, SHA-256 `61f7c6b63cb005c457d320dd75be937a243dbefa64d3d01652ab3e16ec6e7519`, returned `{"archived_snapshots": {}}`.
  - Dual cell HTTP: `https://archive.org/wayback/available?url=http://subspacecodes.uni-bayreuth.de/table/2/8/4/5/` at `2026-12-21T21:48:36Z`, HTTP 200, SHA-256 `13b081ef0792d8b9c648fe444882d8d426719d1b354a840ad32c7fa2b044f450`, returned `{"archived_snapshots": {}}`. Bayreuth indexes only `k <= n/2`.
- Newest Wayback capture fetch:
  - URL: `https://web.archive.org/web/20260315045032id_/https://subspacecodes.uni-bayreuth.de/table/2/8/4/3/`
  - UTC: `2026-12-21T21:48:29Z`
  - HTTP status: `200` (`x-archive-orig-date: Sun, 15 Mar 2026 05:16:09 GMT`)
  - Size: 19,635 bytes; SHA-256: `672a630e425257c98adca2de6d5fffcca9fe893aa78704ce15a1666afdb5e324` (matches `claim/bayreuth_2_8_4_3.html` byte for byte).
  - Extracted bounds for `A_2(8,4;3)`: lower bound **1326** (`BraunOstergardWassermann2016` / Ostergard, ALCOMA15; next listed codes: 1312 `BraunReichelt2014`, 1275 `GutierrezMolina2020`, 1024 LMRD), upper bound **1493** (`Ahlswede_Aydinian`, `ilp_1`, `improved_johnson`, `johnson_1`). Best general construction lower bound listed: **1179** (`construction_1`, `construction_ST_A_1`, `pending_dots`), which equals the tabulated upper bound **1179** for codes containing a lifted MRD code.

### Bank Status Source (Kurz Survey, `arXiv:2112.11766`)

- Single honest GET:
  - URL: `https://arxiv.org/abs/2112.11766`
  - UTC: `2026-12-21T21:48:37Z`
  - HTTP status: `200` (`Last-Modified: Mon, 24 Aug 2026 18:38:26 GMT`)
  - Size: 38,689 bytes; SHA-256: `24723303e32759e552581a62d1225c82e1632f1df345be55454c90db8b129dd6` (matches `claim/arxiv_2112_11766_abs.html` byte for byte).
  - Versions listed: `[v1]`, `[v2]`, `[v3]` (`2025-12-20`).
- LaTeX source verification (`https://arxiv.org/e-print/2112.11766`, `2026-12-21T21:50:54Z`, HTTP 200, `chap_subspace_codes_arxiv.tex`):
  - Line 3920: reports `A_2(8, 4; 3) >= 1331` (and `A_2(8, 4; 4) >= 4802`) from Zhou, Chen, Zhang, Shi, and He (WASA 2021, Springer, pp. 253-262) via bipartite minimum point-covering on the union of two known CDCs (no public generator matrices).
  - Lines 4109-4111: reports the general-`q` bound `A_q(8,4;3) >= q^10 + [5,2]_q` (`1179` at `q=2`) and `A_2(8,4;3) >= 1326` via prescribed automorphisms.

The submitted `1353` strictly exceeds Bayreuth `1326` by `+27`, strictly exceeds Kurz/Zhou `1331` by `+22`, satisfies `1353 <= 1493`, and meets the bank's `p1` threshold (`A_2(8,4;3) >= 1332`).

## 2. Literature and Code Search (Last 24 Months: 2025-2026)

### Named arXiv Preprints from the Criterion

Fetched metadata via `https://export.arxiv.org/api/query?id_list=2112.11766,2502.12518,2507.07842,2508.01258,2508.03196,2510.27071,2609.24239` (`2026-12-21T21:49:11Z`, HTTP 200, 7 entries) and inspected full LaTeX sources under `https://arxiv.org/e-print/` for each of the 7 arXiv IDs (`2026-12-21T21:50:54Z-21:50:55Z`, HTTP 200 for all 7):

- `2502.12518v1` (2025-02-18) and `2507.07842v1` (2025-07-10): both cite the existing `(8,1326,4,{3})_2` code as an input block for mixed-dimension constructions; neither improves `A_2(8,4;3)`.
- `2508.01258v1` (2025-08-02), `2508.03196v1` (2025-08-05), `2510.27071v1` (2025-10-31), `2609.24239v1` (2026-09-21): concern Ferrers diagram rank-metric codes and multilevel/inserting constructions for larger parameters; zero claims on `A_2(8,4;3)`.

### Broad 2024-2026 arXiv, OpenAlex, and Web Sweeps

- arXiv API query `all:"constant dimension" OR all:"subspace codes" OR all:"subspace code"` sorted by `submittedDate` descending (`max_results=80`, `2026-12-21T21:49:11Z`, HTTP 200, 80 entries through `2612.24104` on `2026-12-15`). Full LaTeX sources inspected (`2026-12-21T21:50:55Z-21:51:30Z`, HTTP 200) for `2612.24104`, `2611.19070`, `2610.17570`, `2609.33719`, `2607.08239`, `2607.07479`, `2509.18704`, and `2601.03489`: zero claims on `A_2(8,4;3)`.
- OpenAlex API sweeps (`2026-12-21T21:49:41Z-21:50:34Z`, HTTP 200):
  - `https://api.openalex.org/works?search=%22constant-dimension%22+subspace+code&filter=publication_year:2024-2026&sort=publication_date:desc&per-page=50` (329 works total; top 50 inspected).
  - `https://api.openalex.org/works?search=%22constant+dimension%22+%22subspace+codes%22&filter=publication_year:2024-2026&sort=publication_date:desc&per-page=50`.
  - Forward-citation sweep on Kurz `arXiv:2112.11766` (`W4226142752`): `https://api.openalex.org/works?filter=cites:W4226142752,publication_year:2024-2026&sort=publication_date:desc&per-page=50` (10 citing works in 2025-2026).
  - Checked **Singh & Kumar (2026)**, "Constant dimension subspace codes via echelon-Ferrers linkage construction", *Galois Journal of Algebra* 2(4), pp. 36-46 (`https://doi.org/10.65908/gja.2026.8503.1041`, PDF `https://gja.intrasci.net/article_25158_856821bd2b5bc9082efb1f81f17ea132.pdf` fetched `2026-12-21T21:52:30Z`, HTTP 200, 885,716 bytes): all 35 improved CDC lower bounds are for `A_q(n,4;3)` with `n in {13..19}` and `q in {4,5,7,8,9}`; `q=2` and `n=8` are explicitly not improved.
  - Checked **Singh & Singh (2026)** (*Advances in Mathematics of Communications*, DOI `10.3934/amc.2026054`): targets `A_q(3k+h,4;k)` for `k >= 5`.
  - Checked journal publications corresponding to the arXiv preprints above: `10.1109/tit.2025.3645311` (`2502.12518`), `10.1109/tit.2026.3708681` (`2508.01258`), `10.1007/s10623-025-01666-0` (`2508.03196`), `10.1007/s10623-026-01820-2` (`2507.07842`), `10.1007/s12095-026-00920-z` (`2510.27071`).
  - Checked `https://aixiv.online/pdf/2612.01072` (`2026-12-21T21:54:00Z`, HTTP 200, 245,988 bytes): concerns `(n,4)` difference triangle sets, not subspace codes.
  - Web searches (`2026-12-21`) for `"A_2(8,4;3)"`, `"A_2(8, 4; 3)"`, `"A_2(8,4;5)"`, `"1353"`, `"1332"`, `"1331"`, `"1326"`, and targeted site queries across `zenodo.org`, `github.com`, `aixiv.online`, `verifyhash.org`, `mathoverflow.net`, and `combinatorics.org` found no bound above `1331` for `A_2(8,4;3)`.

### Zenodo Public Records (Including Concept `25161089`, Versions 1.0-1.7)

- Zenodo API query `https://zenodo.org/api/records?q=%22subspace+code%22+OR+%22subspace+codes%22&sort=mostrecent&size=25` (`2026-12-21T21:48:56Z`, HTTP 200, 5 total hits):
  - Concept `25161089` (latest version 1.7, record `25180047`, `2026-12-14`): checked all 8 version DOIs (`25161090` v1.0, `25164848` v1.1, `25166109` v1.2, `25167942` v1.3, `25173544` v1.4, `25176228` v1.5, `25178234` v1.6, `25180047` v1.7) via DataCite API (`https://api.datacite.org/dois/10.5281/zenodo.25161090` through `https://api.datacite.org/dois/10.5281/zenodo.25180047`, `2026-12-21T21:52:32Z-21:53:12Z`, HTTP 200), the Zenodo landing page (`https://zenodo.org/records/25161089`, `2026-12-21T21:52:33Z`, HTTP 200, redirected to `25180047`), and direct file fetches `README.md` (`25161090`, `2026-12-21T21:53:54Z`, HTTP 200), `README_v1.md` (`25180047`, `2026-12-21T21:54:46Z`, HTTP 200), `README_v1_4.md` (`25180047`, `2026-12-21T21:55:37Z`, HTTP 200; and `25173544`, HTTP 200), `README_v1_7.md` (`25180047`, `2026-12-21T21:54:45Z`, HTTP 200), and `SHA256SUMS_v1_7` (`25180047`, `2026-12-21T21:54:56Z`, HTTP 200).
    - Confirmed zero versions of concept `25161089` contain an `A_2(8,4;3)` code or the 1,353-plane witness. Version 1.0 covers `A_2(9..12,4;4)`, `A_2(11..12,4;5)`, `A_q(8,4;3)` for `q in {3,5,7,8,9}` only, and mixed-dimension `A_2(8,3)`, `A_2(9,3)`, `A_2(9,4)`; version 1.3 corrects `A_3(7,4;3)`; version 1.4 gives mixed-dimension `A_2(8,3) >= 6412` (5,005 four-spaces + 704 planes + 701 five-spaces + `{0}` + `GF(2)^8`, mentioning `A_2(8,4;3)` only to cite the upper bound 1,493 from `arXiv:1601.02864`); versions 1.1, 1.2, 1.5, 1.6 cover permutation codes, difference triangle sets, and non-binary Hamming upper bounds; version 1.7 adds `A_q(7,4;3)` for `q in {4,5,7,8,9}`, `A_4(9,4;4) >= 1,080,048,961`, and 20 non-binary mixed-dimension bounds.
  - Record `25150216` (concept `25150215`, `2026-12-13`, VerifyHash, fetched `2026-12-21T21:50:48Z`, HTTP 200): `A_2(8,4;4) >= 5,005` only.
  - Record `25084130` (concept `25084129`, `2026-12-11`, Bailera-Crnkovic-Svob, fetched `2026-12-21T21:51:02Z`, HTTP 200): propelinear subgroup codes (`arXiv:2612.24104`), no `A_2(8,4;3)` code.
  - Record `24802498` (fetched `2026-12-21T21:50:59Z`, HTTP 410 Gone): withdrawn record on five-plus-five split subspace codes (`n=10`).

### GitHub Repositories and Release Assets (Unauthenticated Public API)

Searched `https://api.github.com/search/repositories` (`2026-12-21T21:49:09Z-21:49:10Z`, HTTP 200) for `subspace code OR subspace codes`, `"constant dimension" code OR subspacecodes`, and `VerifyHash OR A_2 subspace`, and inspected trees, READMEs, and releases (`2026-12-21T21:49:35Z-21:54:46Z`, HTTP 200):

- `verifyhash/record-subspace-code-a2-8-4-4-5005` (release `v1.0.0`, `2026-12-13`, asset `SHA256SUMS.ots`): `A_2(8,4;4) >= 5,005` only.
- `verifyhash/coding-theory-records` (pushed `2026-12-21T21:12:01Z`, releases through `v1.53.0`, 55 release directories inspected): covers linear, LCD, HSO/QECC, constant-weight, and real Grassmannian packings (squared chordal distance); no binary subspace code for `A_2(8,4;3)`.
- `jboisclair1/constant-dimension-codes` (pushed `2026-11-21`, 0 releases): contains only `A_3_7_4_3_6999.txt` (`A_3(7,4;3) >= 6,999`) and `README.md`.
- `Bailera/propelinear-subgroup-codes` (release `v1.0.0`, `2026-12-11`, 0 binary assets): no `A_2(8,4;3)` code.
- `owhs/code-table-improvements` (pushed `2026-10-17`, 415 tree entries) and `TheBenMeadows/code-table-search` (pushed `2026-11-25`, 326 tree entries): zero subspace-code files.

## 3. V3R1T4S Repository (`TROPHY_CASE.md`, `known-knowns/`, Pull Requests)

- `TROPHY_CASE.md` (53 rows): no constant-dimension subspace code rows.
- `known-knowns/` directory listing (98 directories): includes `binary-q-fano-plane-s2-2-3-7` and `mixed-dimension-subspace-codes-binary`; no `constant-dimension-subspace-codes-table` folder.
- Unauthenticated public GitHub API checks on `elder-plinius/V3R1T4S` (`2026-12-21T21:49:06Z-21:55:36Z`, HTTP 200):
  - `https://api.github.com/search/issues?q=repo:elder-plinius/V3R1T4S+is:pr+subspace` (20 PRs), `+constant-dimension` (24 PRs), `+A_2` (7 PRs), `+1353` (1 unrelated PR #1170), `+"8,4;3"` (0 PRs), `+"8,4;5"` (0 PRs), `+"1331"` (1 unrelated PR #1331), `+"1326"` (3 unrelated PRs), plus the 100 most recently updated PRs via `https://api.github.com/repos/elder-plinius/V3R1T4S/pulls?state=all&sort=updated&direction=desc&per_page=100`.
  - Existing open `constant-dimension-subspace-codes-table` PRs are `#1450`-`#1454` (`A_q(7,4;3)` for `q in {4,5,7,8,9}`), `#1456`-`#1459` (`A_2(12,4;4)`, `A_2(17..19,4;4)`), and `#1494` (`A_4(9,4;4)`). Closed subspace PRs are `#1455` (`mixed-dimension-subspace-codes-binary: A_2(8,3) >= 6412`) and `#1128` (`binary-q-fano-plane-s2-2-3-7`). Open equidistant subspace PRs are `#1526` (`B_2(8,1;4) >= 57`) and `#1527` (`B_2(10,1;5) >= 76`).
  - Zero open or closed PRs claim `A_2(8,4;3)` or `A_2(8,4;5)`.

## 4. Comparison With Published Objects in the Cell and Neighbouring Cells

### Within Cell `A_2(8,4;3)`

- **Construction origin:** The submitted 1,353-plane code is constructed from scratch in `claim/certificate.py` as 23 orbits (`21` orbits of length `63`, `1` orbit of length `9`, `1` orbit of length `21`: `21*63 + 9 + 21 = 1353`) under the order-63 cyclic group acting as multiplication by `x mod (x^6+x+1)` on `GF(64)` and `x mod (x^2+x+1)` on `GF(4)` on `GF(64) + GF(4) = GF(2)^8`. It is not seeded from a third-party published code, nor obtained by local edit or relabelling of the 1,326 code or the unpublished 1,331 code.
- **Structural invariants:** Point degrees over the 255 nonzero vectors of `GF(2)^8` are 28 (3 points of `{0} + GF(4)`), 37 (189 points), and 38 (63 points). Every hyperplane (`GF(2)^7`) contains between 161 and 167 planes.
- **Margin:** Exceeds Bayreuth `1326` (Braun-Ostergard-Wassermann 2016) by `+27` (`+2.04%`), exceeds Zhou et al. (WASA 2021) / Kurz `1331` by `+22` (`+1.65%`), and exceeds the Etzion-Silberstein/Kurz lifted-MRD ceiling `1179` by `+174`.

### Neighbouring Cells and Propagation Rules

Archived Bayreuth snapshots for neighbouring cells were fetched from Wayback on `2026-12-21T21:53:54Z-21:54:30Z` (HTTP 200):

- **From `A_2(9,4;3)` (Bayreuth Wayback `2026-03-15`: `5986..6205`):** Restricting a `(9,4;3)_2` code to a hyperplane `H = GF(2)^8` yields a valid `(8,4;3)_2` code. Each 3-space in `GF(2)^9` lies in `[9-3, 8-3]_2 = 2^6 - 1 = 63` of the `[9,8]_2 = 2^9 - 1 = 511` hyperplanes, so the exact averaging fraction is `[8,3]_2 / [9,3]_2 = 97,155 / 788,035 = 63/511 = 9/73 = 0.123288`.
  - For the best-known `A_2(9,4;3) = 5,986`, the exact average hyperplane restriction is `5,986 * 9/73 = 738` planes (`<< 1,353`).
  - Even at the tabulated upper bound `A_2(9,4;3) <= 6,205`, the average hyperplane restriction is `6,205 * 9/73 = 765` planes (`<< 1,353`).
  - Projection modulo a 1-space does not preserve minimum distance `d_S >= 4` for 3-spaces avoiding the point (and drops dimension to 2 for those containing it).
- **From `A_2(9,4;4)` (Bayreuth Wayback `2026-03-15`: `36,945..50,861`; Zenodo `25161089` v1.0: `38,969`):** Taking the quotient `U / P` of all 4-spaces containing a fixed 1-space `P` yields a valid `(8,4;3)_2` code (`dim((U/P) cap (V/P)) = dim(U cap V) - 1 <= 1`). The exact averaging fraction is `[8,3]_2 / [9,4]_2 = 97,155 / 3,309,747 = 15/511 = 0.029354`.
  - For Bayreuth `36,945`: average `= 36,945 * 15/511 = 1,084.49` planes.
  - For Zenodo `25161089` `38,969`: average `= 38,969 * 15/511 = 1,143.90` planes (`<< 1,353`).
- **From `A_2(8,4;4)` (Bayreuth `4801`, Kurz/Zhou `4802`, VerifyHash `5005`, upper bound `6477`):** No distance-preserving restriction or deletion maps `A_2(8,4;4)` to `A_2(8,4;3)`. Distinct 4-spaces at `d_S = 4` may share a 2-space, so selecting 3-subspaces inside them can share that 2-space and drop to `d_S = 2`; intersecting with a hyperplane lands in `GF(2)^7`, where any `(7,4;3)_2` code has size at most `A_2(7,4;3) <= 381`.
- **From `A_2(7,4;3)` (Bayreuth Wayback `2026-03-11`: `333..381`):** Embedding `GF(2)^7` in `GF(2)^8` gives at most `333` (and at most `381` under the upper bound). Standard lifted-MRD (`2^10 = 1,024`) plus echelon-Ferrers, pending-dots, or linkage constructions from lower dimensions are capped at `1,179`.

No trivial edit or propagation rule from any published object in the cell or its neighbouring cells yields 1,353 planes.

## 5. Coverage Limits

- Live `subspacecodes.uni-bayreuth.de` timed out after 20 s; the newest Wayback capture (`2026-03-15`) was used per the target criterion.
- Three publisher-paywalled 2026 journal articles surfaced by OpenAlex (`10.1016/j.disc.2026.115236`, `10.1007/s12095-026-00897-9`, `10.1007/s00200-026-00729-6`) could not be inspected in full text; their titles and bibliographic contexts concern multilevel, parallel linkage, and echelon-Ferrers inserting constructions (which for `k=3, d=4` target larger `n` or are bounded by `1179` at `n=8` when containing a lifted MRD code).
- Three Zenodo search API queries (`"constant dimension" subspace`, `"A_2(8,4;3)" ...`, `"1353" subspace`) and `/api/records/25180047/versions` timed out on Zenodo's backend (no retries performed); all 8 versions of concept `25161089` were instead verified completely via DataCite, the Zenodo landing page, and direct README downloads.

## Verdict

The submitted explicit binary constant-dimension subspace code of size `1,353` for `A_2(8,4;3)` is independently constructed from scratch, strictly beats the Bayreuth table (`1,326`, `+27`), strictly beats the Kurz survey / Zhou et al. value (`1,331`, `+22`), does not appear in any checked 2025-2026 paper, Zenodo record (including concept `25161089` v1.0-1.7), GitHub repository or release asset, or V3R1T4S PR/table, and does not follow by trivial edits or propagation from neighbouring cells.

pass: true
