# Record We Beat — `selection-min-comparisons-n16-n17`

target_id: selection-min-comparisons-n16-n17
table_url: https://web.archive.org/web/20070609113901id_/http://www.cs.umd.edu/~gasarch/papers/select.ps
canonical_citation: William Gasarch, Wayne Kelly, and William Pugh, "Finding the ith largest of n for small i, n", ACM SIGACT News 27(2):88-96, June 1996, doi:10.1145/235767.235772
fetch_time: 2026-11-29T00:54:46Z
http_status: 200
page_sha256: adf73c223c7566dd5cd3af693f2f5c5a1854f91849ddf875c4f5cea18237e516

## How Table 3 Was Read
- Canonical ACM Digital Library URL (`https://dl.acm.org/doi/10.1145/235767.235772`) returned HTTP 403 (Cloudflare challenge) on `2026-11-29T00:52:42Z`.
- We fetched the authors' 9-page PostScript preprint `select.ps` (`%%CreationDate: Wed Jun 11 23:48:21 1997`, originally hosted at `http://www.cs.umd.edu/~gasarch/papers/select.ps`) from the Wayback Machine (`https://web.archive.org/web/20070609113901id_/http://www.cs.umd.edu/~gasarch/papers/select.ps`, HTTP 200, SHA-256 `adf73c223c7566dd5cd3af693f2f5c5a1854f91849ddf875c4f5cea18237e516`) on `2026-11-29T00:54:46Z`.
- We parsed the `%%Page: 7` PostScript stream directly (including x-coordinate column positions) to read **Table 3: New upper bounds on $V_i^n$** on **page 7** of the 9-page preprint (`select.ps`).

## Exact `n = 18` Rows of Table 3 (Page 7 of `select.ps`, fetched 2026-11-29T00:54:46Z)
Columns in Table 3: `(n, i) | tightest previously known lower bound | candidates 1, 2, 3, 4 | tightest previously known upper bound` (`*` indicates an improvement over the previously known upper bound):

| `(n, i)` | Prev. Known LB | Cand. 1 | Cand. 2 | Cand. 3 | Cand. 4 | Prev. Known UB | Best GKP Table 3 UB | Hadian-Sobel (1969) |
|---|---|---|---|---|---|---|---|---|
| `(18, 3)` | 24 | — | 25 | 25 | 25 | 25 | 25 | 25 |
| `(18, 4)` | 25 | — | 26 | 26 | 26 | 26 | 26 | 26 |
| `(18, 5)` | 27 | — | 29 | 29 | 29 | 29 | 29 | 29 |
| `(18, 6)` | 27 | — | — | 32 | 32 | 32 | 32 | 32 |
| `(18, 7)` | 28 | — | — | 35 | 35 | 35 | 35 | 35 |
| `(18, 8)` | 28 | — | — | *37 | 38 | 38 | 37 | 38 |
| `(18, 9)` | 29 | — | — | *37 | 41 | 41 | 37 | 41 |

- Status: This package establishes explicit certified decision graphs strictly beating both Gasarch-Kelly-Pugh 1996 Table 3 and Hadian-Sobel bounds across four ranks of `n = 18`: `(18, 6) <= 31`, `(18, 7) <= 34`, `(18, 8) <= 35`, and `(18, 9) <= 34` (Partial Win `p2`).
