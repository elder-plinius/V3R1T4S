# NOVELTY verdict: brouwer-qary-unrestricted-a3-a4-a5, cell A3(15,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T03:29:34Z

## Claim under review

A3(15,5) >= 10206, object object/A3-15-5-10206words.txt. `shasum -a 256` on the package file: `fba75cd633a669357a90af0aefb487e0f02ea6b8ea701aa00511037fea265c8d` (matches the claim).

## 1. Live table (one plain curl request per page)

https://aeb.win.tue.nl/codes/ternary-1.html, fetched 2026-12-10T03:25:19Z (my `date -u` just before the request):

| item | value |
|---|---|
| HTTP status | 200 |
| Date header | Thu, 10 Dec 2026 03:25:19 GMT |
| Last-Modified header | Fri, 04 Dec 2026 09:52:01 GMT |
| ETag | "2870-661cbd3eb07b7" |
| Content-Length | 10352 (body 10352 bytes) |
| sha256 of body | 2adc836d4f035bf700511747f039d2107d838148c123c19506a0ef99a7db67ef |

The page is byte-identical to the claimant's snapshot in the-record-we-beat/RECORD.md (same sha256, same Last-Modified, same ETag).

Cell read by me from the header row (d = 3..15) and rows `15ub` / `15lb`, third column (d = 5): **lower bound 7929, upper bound 29213**. Not an `=` entry.

Notes under the table that touch this cell: "A3(15,5) ≥ 7812" (Laaksonen and Östergård, ICMCTA 2017, LNCS 10495); "A3(14,8) ≥ 123, A3(15,5) ≥ 7929 (Oscar Sanchez, email, 2026-10-17)"; "A3(15,5) ≤ 29213" (Gijswijt, Schrijver, Tanaka 2006). No note gives any value above 7929 for this cell. The introduction states only the trivial cases (d > n, d = n, d = 1, d = 2) and the `ub`/`lb`/`=` convention. The page source contains no HTML comments.

https://aeb.win.tue.nl/codes/ternary.html (contents page): HTTP 200, 894 bytes, "v1.9, 2017-09-07"; it only links to the table page and cites Brouwer, Hämäläinen, Östergård, Sloane (1998). No values.

## 2. Values derived by one standard step from the printed neighbouring cells

| relation | source cell (live lb) | value for A3(15,5) |
|---|---|---|
| lengthening A3(15,5) >= A3(14,5) | A3(14,5) lb 6561 | 6561 |
| shortening A3(15,5) >= ceil(A3(16,5)/3) | A3(16,5) lb 19683 | 6561 |
| shortening from n = 17 | outside the table | none |
| puncturing A3(15,5) >= A3(16,6) | A3(16,6) lb 6561 | 6561 |
| A3(15,5) >= A3(15,6) | A3(15,6) lb 3321 | 3321 |
| even/odd distance relation | does not hold for q = 3 in general; the page states none | none |
| other relations stated on the page | none for this cell | none |

Largest derived value: 6561. Largest value for the cell overall from the page: 7929 (the printed lower bound). Both are below M = 10206.

## 3. Literature and other sources (searched 2026-12-10)

| source | what it gives for A3(15,5) |
|---|---|
| Laaksonen's results page https://www.cs.helsinki.fi/u/ahslaaks/codes/ (HTTP 200) | A3(15,5) ≥ 7812 (ICMCTA 2017) |
| Laaksonen and Östergård, ICMCTA 2017 slides (pdfs.semanticscholar.org copy, HTTP 200, 26 pages, sha256 4c66d9b9...a51) | old table value 6561; "Initial result: A3(15,5) ≥ 7452, Improved result: A3(15,5) ≥ 7812 (360 added codewords)" |
| Springer chapter page for the same paper (link.springer.com/chapter/10.1007/978-3-319-66278-7_19) | HTTP 303 to a single plain request; not followed further. The value is established by the two sources above |
| Laaksonen and Östergård, Cryptography and Communications 11 (2019) 881-889, open copy from aaltodoc.aalto.fi (HTTP 200, sha256 2caa0e5a...ea29) | Table 1, n = 15, d = 5: upper 29213, lower 7812 |
| codetables.de, GF(3), n = 15 (three requests, all HTTP 200) | [15,8]: d = 5 (lower = upper); [15,9]: d = 4 (lower = upper); [15,10]: d = 4. So the largest linear [15,k,>=5] ternary code has k = 8, 3^8 = 6561 words, and no linear code reaches 3^9 at this length (upper bound proven), so no longer linear code shortens to more than 6561 words at length 15 |
| Zenodo record 24979638 (linear code records over GF(2) to GF(9), published 2026-12-08; archive downloaded, sha256 8b3796a4...f54d) | its 91 GF(3) records (submissions/tier1_magma_verified/tier1_gf3.json) all have n >= 89 and d >= 47; Tier 2 is GF(8) and GF(9) only. Nothing at length 15 or shortening to a length-15 code with d >= 5 above 6561 (impossible anyway by the codetables bound above) |
| Zenodo REST API, size 25 (a first try with size 100 returned HTTP 400 "Page size cannot be greater than 25"): "A_3(15,5)", "A3(15,5)", "ternary codes" "minimum distance 5", "A_3(n,d)", "ternary codes" AND Brouwer, "A3(15", "(15,5)" AND ternary, and others | 0 relevant hits; "ternary codes" "minimum distance 5" gave 14 hits (LCD codes, Reed-Muller weight spectra, edit codes, unrelated), none on unrestricted A3(15,5) |
| Zenodo search UI (https://zenodo.org/search?q=...) for the same four queries | HTTP 200, 18707 bytes each, a script shell with no server-side results; the API results above stand in for it |
| arXiv API (sorted by submission date, 2019 to today): "ternary codes" AND "lower bound"; "A_3(15,5)"; "football pool" OR quiniela; "q-ary codes" AND "lower bounds"; ternary AND "error-correcting codes" AND new; "A_q(n,d)"; "nonbinary codes" AND "lower bounds"; "ternary code" AND "length 15" | no entry gives a value for A3(15,5); the closest (2610.19960, 2612.10234) are asymptotic or about other distance sets |
| General web search for "A3(15,5)" and related phrasing | found the three items below plus the pages above |
| https://github.com/owhs/code-table-improvements (README, ternary_mixed/README.md, commit list) | the source of the table's 7929 (7847, then 7857, then 7929 on 2026-10-16); last commit 2026-10-17; nothing above 7929 |
| https://github.com/AlexOnGidhup/improved-code-bounds (README) | **A_3(15,5) ≥ 8748** (dated 25 November 2026, not on the table), a union of 4 cosets of a linear [15,7] code. Below 10206 |
| https://github.com/loopstudioapp/science (README) | no A3(15,5) entry |
| quinielandia.blogspot.com, "Todas las combinaciones a distancia 5" (football-pool distance-5 records) | mixed triple/double systems of at most 14 matches (largest all-triple entry 11T, 729 columns); nothing for 15 ternary places |
| Bogdanova and Östergård search | their papers found are on quaternary codes (and constant-composition codes); the ternary table is the 1998 Brouwer-Hämäläinen-Östergård-Sloane one, superseded at this cell by the values above |

Largest published value found anywhere: 8748 (GitHub, 2026-11-25), then 7929 (table). Neither is at or above 10206.

## 4. V3R1T4S repository

- TROPHY_CASE.md on main (raw.githubusercontent.com, HTTP 200, 31306 bytes): no mention of A3(15,5), ternary unrestricted codes or brouwer-qary.
- known-knowns/brouwer-qary-unrestricted-a3-a4-a5/ on main: HTTP 404 via the contents API; the known-knowns listing (HTTP 200, 93 entries) has no folder whose name contains tern, qary, mixed, brouwer or unrestricted.
- Search API, `repo:elder-plinius/V3R1T4S is:pr "A3(15,5)"`: total 0. `"brouwer-qary"`: 4 closed PRs (#1202 A3(15,10), #1203 A4(12,7), #1204 A4(12,8), #1205 A4(11,7)), none on this cell. `ternary`: 115 items, none on A3(15,5). `"A3(15"`: only #1202. `"(15,5)"`: total 0.

No existing or pending claim on this cell in that repository.

## 5. Own check of the object and neighbouring cells

Written by me from the definition before looking at verify-it-yourself/ (which I did not read). Script mycheck.py in my scratch folder, standard library only, run with `-I`. Output:

```
M 10206 distinct 10206
min distance >= 5: True None
min distance >= 6: False (a pair at distance exactly 5 exists)
largest shortened subcode (count, place, symbol): (4374, 1, '0')
```

Method: words are length 15 over {0,1,2}; minimum distance >= 5 holds iff, for every set of 4 deleted places (all 1365 sets), the projections are pairwise distinct. A second count gave place 0, symbol 1: 4374 as well (a tie with place 1, symbol 0); the next largest is 3402.

| step | cell | value from this code | live lb | improves? |
|---|---|---|---|---|
| shortening | A3(14,5) | 4374 | 6561 | no |
| puncturing | A3(14,4) | 10206 | 27702 | no |
| lengthening | A3(16,5) | 10206 | 19683 | no |
| distance reduction | A3(15,4) | 10206 | 83106 | no |

This matches the "Neighbouring cells" section of README.md exactly (same four values, same table bounds), and the README claims none of them. Its side remark that a separate A3(16,5) >= 23328 claim shortens to 8748 for this cell I cannot check from this package (averaging only guarantees ceil(23328/3) = 7776); either way it is below 10206.

## Problems found

none for novelty. Notes: the Springer chapter page answered 303 and was not followed; the Zenodo search UI returns no server-side results, so the REST API results are the evidence. An unlisted public value 8748 for this cell exists (GitHub, 2026-11-25); the claim's 10206 is above it, and the README does not mention it, which a submission to the table maintainer could add.

## Reasoning

M = 10206 is strictly greater than the live lower bound 7929, the largest one-step derived value 6561, the published values 7812 (2017, 2019) and 7929 (2026), the unlisted 8748 (GitHub, 2026-11), and the linear-code maximum 6561 (codetables.de, with [15,9] proven to have d <= 4). It is below the upper bound 29213. No arXiv, Zenodo, journal or repository source found on the day gives a value at or above 10206, and V3R1T4S holds no claim on this cell.

pass: true
