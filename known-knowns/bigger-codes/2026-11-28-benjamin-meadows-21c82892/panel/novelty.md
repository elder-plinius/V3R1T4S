# NOVELTY verdict: constant-weight-codes, cell A(24,4,5)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:20:31Z

## Claim under review

object/A-24-4-5-1926words.txt, sha256 21c82892ec44b16e2372cdd8536fd13247ca58b41b04dacc187b916747d91854 (recomputed with `shasum -a 256`, matches). Claimed M = 1926 for A(24,4,5) = A(24,4,19).

Sanity check of the object, written from the definition before looking at verify-it-yourself/ (I did not use the claimant's checker for any number below): my script reads the 24-character 0/1 lines, asserts weight 5 for each, all distinct, and computes the minimum pairwise Hamming distance over all pairs. Output: `words 1926 min dist 4`.

## 1. Live table (Brouwer, Andw.html)

One curl request, fetched at 2026-11-28T17:55:13Z (from `date -u` just before the request).

- HTTP status: 200
- Date: Sat, 28 Nov 2026 17:55:14 GMT
- Last-Modified: Fri, 27 Nov 2026 22:15:29 GMT
- ETag: "1fe2e-6614965db526b"
- Content-Length: 130606 (body 130606 bytes)
- sha256 of body: c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189 (identical to the page recorded in the-record-we-beat/RECORD.md, so the table has not changed since the claimant's fetch)

Cell, section "Bounds on A(n,4,w)" ("For now, lower bounds only. Optimum values are indicated by a dot."), row n = 24, column w = 5:

```
<td><a href="cwc/d4/a24.4.5.1923H">1923</a><sup>Di</sup></td>
```

Lower bound 1923, no dot. Label Di in the reference list: "Di: Kerem Dilker, email 2026-11-26 with 31 new bounds." The d = 4 table only prints w up to n/2 (row 24 has entries for w = 3..12), so the mirror cell A(24,4,19) is not printed separately; by complement it equals this cell. No other note on the page names A(24,4,5) (grep for "24,4,5", "24.4.5" and "A(24" found only the cell itself and unrelated d = 6 / d = 10 notes).

Upper bound: the table gives none for d = 4. The Johnson bound floor(24/5 * A(23,4,4)) with A(23,4,4) = 419 (printed with a dot, optimal, label BJi) gives floor(2011.2) = 2011 (computed). 1926 <= 2011.

## 2. Published papers

- Echols, arXiv:2608.13906 (v1 only, 14 Aug 2026): read the HTML version. Table 1 (124 new codes) filtered for d = 4 in either half of the table: no rows. No value for A(24,4,5). The paper's codes are the cells of its table, so its repository holds nothing for this cell.
- Lysenstoen, arXiv:2607.19550 (v1 only, 21 Jul 2026): d = 6 cells only (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)); grep of the HTML for "(24,4", "1923", "1926" found nothing.
- arXiv API search (https, sorted by submission date) for "constant weight codes" and "constant-weight code": 2025-2026 papers with lower bounds checked:
  - 2611.24958 "Thirteen Improved Binary Constant-Weight Codes with Explicit Cyclic Orbit Certificates": table rows (16,4,7), (20,4,5), (25,4,6) 7800, (29,4,5), (29,6,5), (36..62,4,5). No (24,4,5).
  - 2610.24025 (prescribed-automorphism search): d = 6 cells only.
  - 2611.03682 and 2609.35051 (kissing numbers): weight 8, distance 8 codes.
  - Others in the listing are upper bounds, nonbinary, or unrelated.
- Papers citing Echols (Semantic Scholar citations endpoint, HTTP 200): 2611.24958, 2611.03682, 2610.24025, 2609.35051, all covered above.
- Casey Race, zenodo record 24544651 (zenodo API, HTTP 200, published 2026-11-25): "Thirty-six improved lower bounds ... A(n, 4, w), for 24 <= n <= 30 and 7 <= w <= 15." Weight 5 is outside its range, so no value for this cell.
- Classical constructions the table builds on (partition codes, Etzion-Bitan, group codes, BHLÖ): their values for this cell are superseded in the live cell, which is the maximum the table records; 1923 is the current lower bound.

## 3. V3R1T4S repository

- TROPHY_CASE.md (main, HTTP 200, sha256 83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113): no occurrence of "24,4,5", "24;4;5", "24-4-5", "A(24,4".
- known-knowns/bigger-codes/INDEX.csv (main, HTTP 200, sha256 e7ed745ea3299877231732acb040b97d5e7953c04ef7a76f228856d3b92e2ff7): no d = 4 rows at all.
- GitHub issue search for PRs with "A(24,4,5)": total_count 0.
- Pulls list (state=all, 100 per page): pages 1-14 returned HTTP 200 with 1216 distinct PRs (page 14 had 16, so the list ended there). No title matches A(24,4,5) or A(24,4,19), and no title names any A(n,4,w) cell. Two extra pages I requested past the end (15, 16) answered 403 rate limit; they were not needed since page 14 was short, and I did not retry.

## 4. Derived codes from neighbouring cells

Hosted files downloaded once each from aeb.win.tue.nl/codes/cwc/d4/ (all HTTP 200):

| file | cell | sha256 | expanded size | min dist |
|---|---|---|---|---|
| i25.5 | A(25,4,5) = 2380 | 1eccab7a24a5fd7f64221f311d16fb34b74f1270dcd9ffb4a14ad64e704317ab | 2380 (orbit expansion under the 3 given permutations, strings read right to left; left to right gave min dist 2, so that reading was rejected) | 4 |
| a25.4.6.7800H | A(25,4,6) = 7800 | b5884b82d8e59118c03d6f5e10d3e3487b1738687f38f877cfe377e13ec37a9e | 7800 | 4 |
| a24.4.5.1923H | A(24,4,5) = 1923 (the cell's own code) | 2364a84bcbdbe9578a01db791b78ae983b2498905a9cd3f4c56fcea67b4c6462 | 1923 | 4 |

Results (my script derive.py in my scratch folder):

- Shortening (25,4,5), keep words with 0 at a coordinate: every column has weight 476, so the best is 2380 - 476 = 1904 (built and checked: size 1904, min dist 4).
- Shortening (25,4,6), keep words with 1 at a coordinate and delete it: every column has weight 1872, best 1872 (built and checked: size 1872, min dist 4).
- Lengthening (23,4,5) = 1771 (append a 0) and (23,4,4) = 419 (append a 1): neither cell has a hosted file; the values themselves are 1771 and 419.
- Complements: the mirror cells are the same codes complemented and give the same sizes.

Largest derived value: 1923 (the cell's own hosted code); the best derived from neighbours is 1904. All are below 1926.

## Problems found

None for novelty. One process note: an initial pair of arXiv API requests over http returned 301 redirects with empty bodies, and one stray request to an arxiv.org search path went out by mistake; the API queries were then made once each over https. The two GitHub pages past the end of the pulls list returned 403 (rate limit) and were not retried.

## Reasoning

M = 1926 is strictly greater than the live table's lower bound 1923 for A(24,4,5) (the mirror cell is not printed and equals it), greater than every value found in Echols, Lysenstoen, the newer arXiv papers, the Race zenodo record and the V3R1T4S repository (none list this cell), and greater than every code derivable by shortening or lengthening the hosted neighbouring codes (best 1904). It does not exceed the Johnson upper bound 2011.

pass: true
