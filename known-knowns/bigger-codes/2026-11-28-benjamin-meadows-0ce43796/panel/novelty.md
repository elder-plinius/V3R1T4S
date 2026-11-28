# NOVELTY verdict: constant-weight-codes, cell A(28,10,14)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:22:22Z

## Claim under review

A(28,10,14) >= 828, object/A-28-10-14-828words.txt. My own check (scratch script objcheck.py, written from the definition; I did not read verify-it-yourself/ at any point):

```
0ce43796a1f9b8f4d26fdbd9f9d5e59446efd4c958ee2de19a30030a59c69b46  object/A-28-10-14-828words.txt
M 828 min_dist 10
```

(every word length 28 over 0/1, weight 14, all distinct, all 342378 pairs checked.)

## 1. Brouwer's live table

One plain curl request, started `2026-11-28T17:55:12Z` (date -u).

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Sat, 28 Nov 2026 17:55:13 GMT |
| Last-Modified | Fri, 27 Nov 2026 22:15:29 GMT |
| ETag | "1fe2e-6614965db526b" |
| Content-Length | 130606 (file 130606 bytes) |
| sha256 | c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189 |

Same Last-Modified, length and sha256 as the claimant's snapshot in the-record-we-beat/RECORD.md. The cell, section "Bounds on A(n,10,w)", row 28, last column (w = 14 = n/2, so the mirror cell A(28,10,14) is the same cell):

```
<td><a href="cwc/d10/a28.10.14.817H">817</a><sup>Ol</sup>-2628<sup>KKT</sup></td>
```

Lower bound 817 (Ol: "Antoine Olivier, emails 2026-10-10/19/22, with 2+10+3 new codes."), upper bound 2628 (KKT). Other notes on the page that name this cell: the Nu reference lists "A(28,10,13) >= 756, A(28,10,14) >= 790"; the E (Echols) reference names no individual cell. 828 > 817 and 828 <= 2628.

## 2. arXiv

- arXiv:2608.13906 (Echols), HTML version, Table 1 row: `28 10 14 812 814 +2`, so 814. Its code repository (github.com/williamechols/cwc-seeded-tabu-search, `codes/` folder page, HTTP 200) has `28_10_14_814.txt` and no larger file for this cell. (One attempt via the GitHub REST tree API returned 403 "API rate limit exceeded"; I did not retry it and used the repository's web page instead.)
- arXiv:2607.19550 (Lysenstoen), HTML version: no (28,10,14) value and no d = 10 cell at all (only d = 6 cells).
- arXiv API searches for "constant weight codes" and "constant-weight code" sorted by submission date (both HTTP 200 over https; the http URLs answered 301). 2025-2026 papers on lower bounds checked in HTML: 2611.24958 (thirteen cyclic codes, all d = 4 or 6), 2610.24025 (prescribed-automorphism search; n = 28 cells only for d = 6, 8), 2611.03682 (kissing numbers), 2603.00174 (Rosin; Table 1 has no (28,10,14)). Papers citing Echols (Semantic Scholar API, HTTP 200): 2611.24958, 2611.03682, 2610.24025, 2609.35051; the last (YZW in the table's references) has no (28,10,14) and no A(n,10,w) entry. None lists a value for this cell.
- Table references that plausibly cover this cell: Ol (emails, the 817 itself), Nu (790), E (814). All below 828.

## 3. V3R1T4S repository

- TROPHY_CASE.md (raw, main, HTTP 200, 100 lines) and known-knowns/bigger-codes/INDEX.csv (raw, main, HTTP 200, 31 lines): no entry for A(28,10,14); the only n = 28 rows are d = 8 cells.
- GitHub search API over the repository's pull requests: `"A(28,10,14)"` total_count 0; `28,10,14 in:title` total_count 0. Control query `constant-weight` returned 48 PRs (open and closed); none of their titles names (28,10,14). The pulls web page is script-rendered and showed no readable rows, so the search API is the evidence used.

## 4. Derived codes from hosted neighbour codes

Neighbour cells as listed: (27,10,14) = (27,10,13) by complement, hosted `cwc/d10/a27.10.13.425H` (HTTP 200, Last-Modified Sun, 02 Aug 2026 11:05:44 GMT, sha256 a610fa4e...1170); (29,10,15) = (29,10,14), hosted `cwc/d10/i29.14` (HTTP 200, Last-Modified Sat, 10 Apr 2010 15:09:22 GMT, sha256 ea92e364...997d), a two-orbit file under a permutation group on coordinates 0..27. Expanding the orbits with coordinates read left to right gives 39312 words at distance 2; read right to left it gives exactly 1458 words at distance 10, matching the table, so that reading was used (scratch script orbit_try.py). Output of my scratch script derive.py:

```
A(27,10,13) hosted: n=27 w=13 M=425 min_dist=10 OK
A(29,10,14) hosted orbit: n=29 w=14 M=1458 min_dist=10 OK
shortened code: n=28 w=14 M=756 min_dist=10 OK
per-coordinate zero counts: [756 x 28, 702]
lengthen (27,10,13)+1: 425
lengthen complement (27,10,14)+0: 425
shorten (29,10,14) keep 0 at best coord 0: 756
shorten complement (29,10,15) keep 1 at best coord 0: 756
max derived: 756
```

Largest derived value 756 < 828.

## Problems found

none. (Side note on the review itself: one GitHub REST request was rate-limited (403) and was covered by the repository web page rather than retried.)

## Reasoning

828 is strictly greater than the live table's lower bound 817 (page unchanged since the claimant's fetch, same sha256), than Echols's 814 (paper and repository), than the Nu value 790 noted on the page, than every value derived from the hosted neighbour codes (max 756), and no arXiv paper from 2025-2026 I found lists this cell. No claim on this cell exists in the V3R1T4S trophy case, index, or pull requests. 828 does not exceed the upper bound 2628.

pass: true
