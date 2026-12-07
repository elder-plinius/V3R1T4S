# NOVELTY verdict: constant-weight-codes, cell A(26,8,9)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-03T23:11:25Z

## Claim under review

A(26,8,9) >= 891, object file object/A-26-8-9-891words.txt. `shasum -a 256` of the object in the package: `2246f80fb08cdb2b33e157565fd96bc150d00ef088e66ac196fe1d5d20173120` (matches the claim).

My own check script (derive.py in my scratch folder, Python standard library, run with `-I`) was written from the definition before I looked at verify-it-yourself/; I did not run or read the claimant's checker. Its output for the object: `object: M=891 valid as (26,8,9) code, min distance 8` (length 26, alphabet 0/1, every weight 9, all distinct, all pairs at distance >= 8). It also reports `object words also in hosted 890 code: 856`, which agrees with the README.

## 1. Live Brouwer table

One plain curl request to https://aeb.win.tue.nl/codes/Andw.html, started at `2026-12-03T23:08:53Z` (date -u):

- HTTP status: `200`
- Date: `Thu, 03 Dec 2026 23:08:54 GMT`
- Last-Modified: `Thu, 03 Dec 2026 01:01:20 GMT`
- Content-Length: `131004`
- ETag: `"1ffbc-661b04c34d3ef"`
- sha256 of body: `6cc817057f8f6a6df2ca846e002e0a1a22e499065a928f56724dcae8ceb80eb7` (identical to the page recorded in the-record-we-beat/RECORD.md)

Cell, section "Bounds on A(n,8,w)", row 26, column w=9:

```
<td><a href="cwc/d8/a26.8.9.890H">890</a><sup>E</sup>-1901<sup>Po</sup></td>
```

Lower bound 890 (label E), upper bound 1901 (label Po). The table only prints w <= n/2 (columns 5..14), so the mirror cell A(26,8,17) is not printed separately; it is the same cell by complement.

Label E in the reference list: "William Echols, arXiv:2608.13906 (with 126 new codes) and email 2026-08-08 (with 6 new codes, removing five items from the list of lost codes)." A grep of the page for `26,8,9` and `26,8,17` found no note or comment naming this cell; the d=8 comments block names A(26,8,11), A(26,8,13) and others, but not (26,8,9).

891 > 890 and 891 <= 1901.

## 2. Published papers

- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search", v1 2026-08-14), HTML version, HTTP 200. Table 1 row: `26 8 9 887 890 +3`. Its data repository (github.com/williamechols/cwc-seeded-tabu-search, one GitHub API tree request, HTTP 200, 140 paths, not truncated) holds exactly one file for this cell: `codes/26_8_9_890.txt`. Value 890.
- arXiv:2607.19550 (Lysenstoen, v1 2026-07-21), abstract page HTTP 200: constructs A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) only (all d=6). No value for this cell.
- arXiv API searches (each HTTP 200), sorted by submission date: `all:"constant weight codes"`, `all:"constant-weight code"`, `abs:"constant weight" AND abs:"lower bounds"`. Papers from 2025-2026 that list lower-bound values were read in HTML (each HTTP 200) and grepped for this cell:
  - arXiv:2611.24958 (Adel, thirteen cyclic codes): cells listed are d=4 and d=6 only; no (26,8,9).
  - arXiv:2610.24025 (prescribed-automorphism search): cells named are d=6 cells plus A(28,8,6) and A(29,8,8); the two regex hits for "26 8 17" were inside permutation listings, not values; no (26,8,9).
  - arXiv:2611.03682 (kissing numbers 32-39): only A(n,8,8), n=32..39.
  - arXiv:2603.00174 (Rosin): only A(31,16,13), A(31,16,14) named; no (26,8,9).
- Papers citing Echols (Semantic Scholar citations API, HTTP 200): 2611.24958, 2611.03682, 2610.24025, 2609.35051. The last (kissing-number constructions, HTML HTTP 200) has no hit for this cell and names no A(n,d,w) cell.
- Other recent sources in the table's reference list (Ha, Di, Hu, Mea and others) are e-mails to Brouwer already reflected in the live table; none is a separate publication covering this cell.

Largest published value found: 890.

## 3. V3R1T4S repository

- raw.githubusercontent.com TROPHY_CASE.md (main): HTTP 200, 31306 bytes. Constant-weight entries with d=8 are A(27,8,10), A(27,8,11), A(28,8,9), A(28,8,11), A(28,8,12), A(28,8,14), A(30,8,8), A(33,8,8), A(34,8,7), A(34,8,8), A(45,8,7), A(52..56,8,7). No (26,8,9) or (26,8,17).
- known-knowns/bigger-codes/INDEX.csv (main): HTTP 200, 31 lines; same d=8 cells; no (26,8,9).
- GitHub issue/PR search API (each HTTP 200): `"A(26,8,9)"` -> 0 results; `"26,8,9" OR "26-8-9" OR "26,8,17"` -> 1 result, issue #780 about a subtraction game (unrelated); `is:pr constant-weight` -> 70 results, all listed, none naming (26,8,9) in its title (open and closed included).

No existing or pending claim on this cell in that repository.

## 4. Derived codes from neighbouring hosted codes

Downloaded once each (all HTTP 200, Date `Thu, 03 Dec 2026 23:09:10`-`23:09:11 GMT`):

| file | Last-Modified | sha256 |
|---|---|---|
| cwc/d8/a25.8.9.837H | Tue, 03 Mar 2026 19:16:38 GMT | 49d37fc08b8b4f9bde84301ac7e7ce8cf90e8805e4d93c1350bd9f92526b5bde |
| cwc/d8/a27.8.9.1054H | Wed, 25 Nov 2026 21:35:20 GMT | 19d7ca767f40e0327815b3174cb75326de68bec3b4888447a6b3d120bb568811 |
| cwc/d8/a27.8.10.1765H | Thu, 26 Nov 2026 22:02:09 GMT | 5fbcf9c68aa850c490cfdfa09bc06b304a84bd1bbf372b87c12aa0dc664a7c77 |
| cwc/d8/a26.8.9.890H | Sun, 02 Aug 2026 11:05:44 GMT | 869b2a22ad9dd9cba016540c03af7fd3de438c761d7019778a172b37ab898c3b |

The (25,8,8) cell prints `759-850` with no file link, so only its value is available.

derive.py output (each file first checked as a valid code):

```
a25.8.9.837H: M=837 n=25 w=9 valid, min distance 8
  lengthen (append 0 column) -> A(26,8,9) >= 837
a27.8.9.1054H: M=1054 n=27 w=9 valid, min distance 8
  shorten keep-0 best coordinate -> A(26,8,9) >= 711; (keep-1 would give (26,8,8): 378)
a27.8.10.1765H: M=1765 n=27 w=10 valid, min distance 8
  shorten keep-1 best coordinate -> A(26,8,9) >= 691; (keep-0 would give (26,8,10): 1328)
a26.8.9.890H: M=890 n=26 w=9 valid, min distance 8
```

Lengthening the (25,8,8) code (value 759, append a 1 column) gives at most 759. Complement cells are covered: the mirrors (25,8,16), (27,8,18), (27,8,17) are the same codes complemented, and the keep-0/keep-1 choices on each file account for both. Largest derived value: 837, below 891.

## Problems found

none

## Reasoning

M = 891 is strictly greater than the live table lower bound 890 (page unchanged since the claimant's fetch, same sha256), greater than Echols' 890 (paper and repository), Lysenstoen has no value for the cell, no newer arXiv paper found lists the cell, no V3R1T4S claim exists for it, and the best code derivable from hosted neighbouring codes is 837. 891 does not exceed the upper bound 1901. The improvement is by one word over the hosted 890 code, as the package itself states.

pass: true
