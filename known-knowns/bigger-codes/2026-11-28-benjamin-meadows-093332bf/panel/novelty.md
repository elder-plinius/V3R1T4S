# NOVELTY verdict: constant-weight-codes, cell A(30,10,13)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:21:16Z

## Claim under review

A(30,10,13) >= 945, object/A-30-10-13-945words.txt. `shasum -a 256` of the object: `093332bf18f6eb3d97457c760c85ba7f7c1da1ac08696d4c3b82dc3e764a0a4f` (matches the claim). I wrote my own checks from the definition (derive.py in my scratch folder) and did not open verify-it-yourself/ at any point. My script reads the object as `M = 945 distinct 945 mind 10`: every word has length 30 and weight 13, and every pair is at distance at least 10.

## 1. Brouwer's live table

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, at 2026-11-28T17:55:15Z (from `date -u`):

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Sat, 28 Nov 2026 17:55:16 GMT |
| Last-Modified | Fri, 27 Nov 2026 22:15:29 GMT |
| Content-Length | 130606 |
| ETag | "1fe2e-6614965db526b" |
| sha256 of body | c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189 |

The body is byte-identical to the page snapshot the claimant recorded (same sha256, same Last-Modified).

Section "Bounds on A(n,10,w)". The header columns are w = 6..16 and the row is n = 30. Line 2295 of the page:

```
<td><a href="cwc/d10/a30.10.13.941H">941</a><sup>Bo</sup>-6724<sup>Po</sup></td>
```

The lower bound is 941 and the upper bound is 6724. The table prints only w <= n/2, so the mirror cell A(30,10,17) is the same cell and is not printed separately. Reference "Bo" reads: "Jordan Boisclair, email 2026-08-22, 2026-08-30, 2026-11-20 with 18+90+94 new codes." No note on the page names A(30,10,13) or A(30,10,17); grepping for `30,10,13` and `30,10,17` finds nothing. 945 > 941 and 945 <= 6724.

I downloaded the hosted code for the cell once, cwc/d10/a30.10.13.941H (HTTP 200, Last-Modified Fri, 20 Nov 2026 23:30:56 GMT, Content-Length 8478, sha256 965b15ff...85f0c5, the same as in the claimant's RECORD.md). My script reads it as 941 words of weight 13 with minimum distance 10, so the label value matches the file.

## 2. Published papers

- arXiv:2608.13906 (Echols): abs page HTTP 200, PDF HTTP 200. Table 1 has 124 rows. Its d=10 rows with n = 30 are only (30,10,11) 504 -> 512; it also lists (26,10,13), (27,10,13), (28,10,14) and (31,10,14) 1538 -> 1539. It has no row for (30,10,13) or (30,10,17). The paper's code repository williamechols/cwc-seeded-tabu-search (GitHub contents API, HTTP 200) has 126 files in codes/. The only n=30 d=10 file is `30_10_11_512.txt`. There is no 30_10_13 or 30_10_17 file.
- arXiv:2607.19550 (Lysenstoen): abs page HTTP 200, PDF HTTP 200. The cells it names are all d=6, from A(18,6,5) to A(29,6,8). It has no d=10 value.
- I ran an arXiv API search, sorted by submission date, for "constant weight codes" and for "constant-weight code" (both HTTP 200, 2026-11-28T18:19:39Z). From the 2025-2026 results I opened the ones that list lower-bound values:
  - 2611.24958 (thirteen cyclic-orbit codes) lists only d=4 and d=6 cells.
  - 2610.24025 (prescribed-automorphism search) lists only d=6 and d=8 cells.
  - 2611.03682 (kissing numbers, dimensions 32-39) has no A(30,10,w) value.
  - 2603.00174 (Rosin, a recent source the table names) has no A(3x,10,w) value.
  - 2611.00173 (Chang) is about an upper bound for A(19,6,8), so it does not apply.
- The other recent sources in the table's reference list are e-mails whose values are already in the table, plus Race (zenodo, d=4) and YZW (kissing numbers; no cell in the table carries the YZW label).
- I tried to list papers citing Echols through the Semantic Scholar API. It answered HTTP 429, so I stopped for that URL and did not retry it. Instead I ran one web search (`seek search`) for the arXiv number. It found no further paper with values for this cell.

## 3. V3R1T4S repository

| source | result |
|---|---|
| TROPHY_CASE.md (raw, main branch) | HTTP 200, sha256 83af764f...356113; no `30,10` string |
| known-knowns/bigger-codes/INDEX.csv (raw, main branch) | HTTP 200, sha256 e7ed745e...92e2ff7, 31 lines; no `30,10` string |
| GitHub search API, repo PRs and issues for "A(30,10,13)" | HTTP 200, `"total_count": 0` |
| GitHub search API, repo PRs and issues for "A(30,10,17)" | HTTP 200, `"total_count": 0` |
| GitHub REST pulls listing | HTTP 403 (rate limit); stopped and not retried |
| GitHub web pulls search, `is:pr "30,10,13"` | HTTP 200, `"openCount":0,"closedCount":0` |
| GitHub web pulls search, `is:pr "30,10,17"` | HTTP 200, `"openCount":0,"closedCount":0` |
| Control query, `is:pr "27,8,10"` (a cell with known PRs) | `"openCount":0,"closedCount":2`, so the search does work |

I found no existing or pending claim on this cell in the repository.

## 4. Codes derived from neighbouring cells

I downloaded each hosted file once (every request HTTP 200) and checked its size, weights and minimum distance with my own script before using it:

| source cell (table) | file | verified | implied for (30,10,13) |
|---|---|---|---|
| (29,10,12) = 543 | a29.10.12.543H | 543 words, min distance 10 | append a 1-column: 543 |
| (29,10,13) = 760 Bo | a29.10.13.760H | 760 words, min distance 10 | append a 0-column: 760 |
| (31,10,13) = 1395 g | i31.13 (orbit file) | 1395 words, min distance 10 | shorten, keep 0: 810 at every coordinate |
| (31,10,14) = 1539 E | a31.10.14.1539H | 1539 words, min distance 10 | shorten, keep 1: best 733 (worst 428) |

Notes on the orbit file i31.13. Its generators are in cycle notation: a 31-cycle and a 15-cycle pair. With the leftmost character as coordinate 0, the orbit has 1395 words but minimum distance 6. With the rightmost character as coordinate 0, the orbit has 1395 words and minimum distance 10, so I used that reading. Either way, a group transitive on 31 points gives the same count, 1395*18/31 = 810, at every coordinate.

Complements add nothing. The mirror cells (29,10,16), (29,10,17), (31,10,17) and (31,10,18) are the complements of the same files, and they give the same counts for the mirror cell (30,10,17). The largest value from any derived code is 760. The cell's own hosted code gives 941. Both are below 945.

## Problems found

None that affect novelty. Two lookups were refused by rate limits and I did not retry either one: the Semantic Scholar citation API (429) and the GitHub REST pulls listing (403). The GitHub search API and the web pulls search, together with the control query, still cover the PR check. The arXiv date-sorted searches and a web search cover the check for papers citing Echols.

## Reasoning

M = 945 is greater than:
- the live table's lower bound, 941 (unchanged since the claimant's fetch, identical page bytes);
- every value I found in Echols, Lysenstoen and the newer arXiv papers (none lists this cell);
- every claim in V3R1T4S (none for this cell or its mirror);
- the best code derivable from the hosted neighbouring codes (760).

945 does not exceed the upper bound 6724. The size is new.

pass: true
