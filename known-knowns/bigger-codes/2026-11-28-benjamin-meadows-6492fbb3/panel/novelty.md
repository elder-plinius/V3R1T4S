# NOVELTY verdict: constant-weight-codes, cell A(27,10,13)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-11-28T18:21:17Z

## Claim under review

A(27,10,13) >= 427, object/A-27-10-13-427words.txt. My own `shasum -a 256` of that file: `6492fbb3242dbde3cb745c160115fda73ba015e0e75a01500e44fa68838f27f0` (matches the claim). A sanity check I wrote from the definition (Python standard library, before and without reading verify-it-yourself/) printed `M 427 distinct 427 weights {13} mindist 10`. I did not read the claimant's checker at any point.

## 1. Live Brouwer table

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, started at `2026-11-28T17:55:12Z` (date -u).

| item | value |
|---|---|
| HTTP status | 200 |
| Date | Sat, 28 Nov 2026 17:55:13 GMT |
| Last-Modified | Fri, 27 Nov 2026 22:15:29 GMT |
| ETag | "1fe2e-6614965db526b" |
| Content-Length | 130606 (body 130606 bytes) |
| sha256 of body | c0e0f9ad0bcfa49d9626eaa4ae6f0669a5a60a023674a825232f74050b6dd189 |

The page is byte-identical (same sha256, ETag, Last-Modified) to the copy the claimant recorded in the-record-we-beat/RECORD.md.

Cell, section "Bounds on A(n,10,w)", row 27, column 13 (page source line 2260):

```
<td><a href="cwc/d10/a27.10.13.425H">425</a><sup>E</sup>-1406<sup>KT</sup></td>
```

Lower bound 425 (label E), upper bound 1406 (label KT). The d=10 table lists columns w <= n/2, so the mirror cell A(27,10,14) is not printed separately; it equals this cell. 425 < 427 <= 1406.

Label E in the reference list: "William Echols, arXiv:2608.13906 (with 126 new codes) and email 2026-08-08 (with 6 new codes ...)". A grep of the page for `27,10,13` and `27,10,14` finds no note naming this cell. The Nurmela-Kaikkonen-Östergård note lists A(27,10,11) >= 222 and A(28,10,13) >= 756, A(28,10,14) >= 790 but nothing for A(27,10,13). No recent label (Ad, Bo, Di, Du, Ha, Hu, Mea, Ol, Riy, Sma, Smi, Wu, etc.) is attached to this cell; it still carries E.

## 2. arXiv

- arXiv:2608.13906 (Echols), HTML version, HTTP 200. Table 1 row reads `27 10 13 420 425 +5`, i.e. 425 for this cell. Its code repository (github.com/williamechols/cwc-seeded-tabu-search, tree via the GitHub API, HTTP 200, 140 entries, not truncated) holds `codes/27_10_13_425.txt` and no other file for this cell.
- arXiv:2607.19550 (Lysenstøen), abstract HTTP 200: only d=6 cells (A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)). No value for this cell.
- arXiv API searches (HTTP 200 each), `all:"constant weight codes"` and `all:"constant-weight code"` sorted by submission date. Entries from 2025-2026 relevant to lower bounds: 2611.24958 (Adel, thirteen cyclic codes), 2610.24025 (prescribed-automorphism search), 2611.03682 (kissing numbers via A(n,8,8)), 2611.00173 (upper bound A(19,6,8)), plus 2603.00174 (Rosin, cited by the table). I fetched the HTML of 2611.24958, 2610.24025, 2611.03682 and 2603.00174 (HTTP 200 each). Greps for A(27,...) and for `27 10 13` / `(27,10,13)` / `(27,10,14)` found only A(27,6,*) cells in 2610.24025 and A(27,8,*) / A(27,6,5) rows in 2603.00174; none of them gives a value for A(27,10,13).
- Papers citing Echols (Semantic Scholar citations API, HTTP 200): 2611.24958, 2611.03682, 2610.24025, 2609.35051. 2609.35051 (kissing-number constructions, label YZW on the table; HTML HTTP 200) contains no A(27,10,13) value.

## 3. V3R1T4S repository

- TROPHY_CASE.md (raw, main, HTTP 200): n=27 entries only A(27,6,9), A(27,8,10), A(27,8,11).
- known-knowns/bigger-codes/INDEX.csv (raw, main, HTTP 200): n=27 rows only A(27,6,9), A(27,8,10), A(27,8,11).
- Pull requests, GitHub API `state=all`, 13 pages (all HTTP 200), 1216 PRs created 2026-10-14T01:52:59Z to 2026-11-28T15:54:05Z. No title matches `(27,10,` or `27?10?13/14`. Nearest: #1262 A(27,8,12) and #1261 A(27,8,8), both closed. GitHub issue search for `"27,10,13"` and for `A(27,10` in the repo: total_count 0 for both.

No existing or pending claim on this cell there.

## 4. Derived codes from hosted neighbouring codes

Files downloaded once each from https://aeb.win.tue.nl/codes/cwc/d10/ (HTTP 200 each), checked by my script (my scratch folder, derive.py) for weight and pairwise distance >= 10, then lengthened or shortened at every coordinate:

| file | sha256 (first 16) | verified | operation -> target | best size |
|---|---|---|---|---|
| a26.10.13.234H | bd126fe4b2971eaf | M=234, d=10 | append 0 -> (27,10,13); append 1 -> (27,10,14) | 234 |
| a26.10.12.214H | e56870af046c6cfc | M=214, d=10 | append 1 -> (27,10,13); complement then append 0 -> (27,10,14) | 214 |
| a28.10.14.817H | 7d6670ee15184f18 | M=817, d=10 | keep 1s -> (27,10,13): 412 at coord 21; keep 0s -> (27,10,14): 412 at coord 26 | 412 |
| i28.13 (orbit file) | 1aaa9d5b23f4c1d8 | M=756, d=10 | keep 0s -> (27,10,13): 405 at coord 0; complement (28,10,15) keep 1s gives the same | 405 |

(28,10,14) is its own mirror, so its two slices cover the mirror cell too. The i28.13 file is a generator-plus-base-word orbit file; read with the base word's rightmost character as coordinate 0 its orbit is 756 words at distance 10, matching the table entry 756 (read left to right it gives 9828 words at distance 2, so that reading is wrong).

Script output, last line: `largest derived value: 412`. 412 < 427. The 412 matches the claimant's stated start (412 words from a28.10.14.817H shortened at position 6, a different labelling of the same coordinate up to bit order).

## Problems found

none

## Reasoning

The live table (unchanged since the claimant's fetch) gives 425 for A(27,10,13), with no separate mirror entry. Echols's paper and code repository give 425; Lysenstøen and every newer arXiv paper I found give no value for this cell. The V3R1T4S trophy case, index and all 1216 pull requests contain no claim on it. The best code obtainable by lengthening or shortening the hosted neighbouring codes is 412. 427 is strictly greater than all of these and does not exceed the upper bound 1406.

pass: true
