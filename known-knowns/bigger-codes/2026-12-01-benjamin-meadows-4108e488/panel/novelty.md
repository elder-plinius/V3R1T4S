# NOVELTY verdict: constant-weight-codes, cell A(31,10,14)
context: fresh reviewer (new subagent context started for the NOVELTY role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-01T03:43:08Z

## Claimed size

M = 1777 (object/A-31-10-14-1777words.txt). I checked the file myself with a script I wrote from the definition, before opening and without using verify-it-yourself/:

```
4108e488a7b16012d5428241a709b78d01fd0a5ee5e3506ebdff875b0c68cdef  object/A-31-10-14-1777words.txt
M 1777 distinct 1777 weights [14]
min_d 10
```

## 1. Brouwer's live table

I fetched it once with curl at 2026-12-01T03:35:43Z (taken from `date -u` just before the request).

- HTTP status 200, `date: Tue, 01 Dec 2026 03:35:44 GMT`, `last-modified: Mon, 30 Nov 2026 16:59:23 GMT`, `content-length: 130741`
- sha256 of the body: `eec97e7cc0cbdca4359f3cd4a1ff7134e5b1db053826167b2622ecb3fdfcb4ef`. This matches the sha256 and Last-Modified in the-record-we-beat/RECORD.md, so the page has not changed since the claimant fetched it.
- The d=10 table, row 31, column w=14: the cell's link points to cwc/d10/a31.10.14.1771H and its text reads "1771 Mea - 13519 Po" (lower bound with superscript Mea, upper bound with superscript Po). The lower bound is **1771** and the upper bound is **13519**.
- Mirror cell A(31,10,17): the n=31 row only prints columns up to w=15, so the mirror has no separate entry. The w=14 cell covers it.
- Label Mea: "Benjamin Meadows, A(30,12,9) ≥ 45 and more (emails, 2026-11-26,27,28)". Label Po: "Sven Polak, Semidefinite programming bounds for constant weight codes, arXiv:1703.05171".
- No note on the page names A(31,10,14) or A(31,10,17). This includes the d=10 comments, the lost-codes list and the errata. I grepped for `31,10,14`, `31,10,17` and `a31.10.14`.
- I downloaded the hosted 1771 code (cwc/d10/a31.10.14.1771H) and checked it with my script: M=1771, minimum distance 10.

1777 > 1771 and 1777 ≤ 13519.

## 2. arXiv papers

- **Echols, arXiv:2608.13906.** Table 1 has the row `| 31 | 10 | 14 | 1538 | 1539 | +1 |`, so its value for this cell is **1539**. The code repository the paper names (github.com/williamechols/cwc-seeded-tabu-search, file tree read once through the GitHub API, HTTP 200, 140 files) has `codes/31_10_14_1539.txt` and no file for (31,10,17).
- **Lysenstoen, arXiv:2607.19550.** The abstract and the table's note on label L cover only d=6 cells (A(23,6,10), A(23,6,11), A(24,6,8), A(24,6,10)) plus A(32,8,8). It gives no value for this cell.
- **Newer papers.** I ran two arXiv API searches over https, both HTTP 200: "constant weight codes" and "constant-weight code", sorted by submission date. I also pulled the Semantic Scholar list of papers citing Echols (HTTP 200, 4 citing papers). I read every relevant 2025–2026 hit:
  - 2611.24958 (Iskandar, 13 codes): only d=4 and d=6 cells.
  - 2610.24025 (prescribed-automorphism search): its cells have previous values 5558 to 41216, none of which match this cell's history. Every value it lists is now in the table, and this cell shows 1771.
  - 2603.00174 (Rosin): its d=10 rows are only (22,10,8), (25,10,8) and (28,10,7).
  - 2611.03682 and 2609.35051 (kissing numbers): their codes are d=8, w=8, not this cell.
  - 2611.00173 (Chang): an upper bound for A(19,6,8).

  None of these lists a value for A(31,10,14) or A(31,10,17).
- **Recent sources named on the table.** The table names email contributors such as Bo, Di, Can, Dz and Du. Any code they sent would show up in the cell itself, and the cell's current lower bound is the Mea entry at 1771.

## 3. The V3R1T4S repository (read only)

- TROPHY_CASE.md on main: HTTP 200, sha256 `83af764f5a6551a5a27bbb135324931659bda04e60b66a2c0e711b991b356113`. known-knowns/bigger-codes/INDEX.csv on main: HTTP 200, sha256 `e7ed745ea3299877231732acb040b97d5e7953c04ef7a76f228856d3b92e2ff7`. Neither mentions A(31,10,14) or A(31,10,17). The only n=31 entries are the upper-bound items A(31,12,10) and A(31,12,11).
- GitHub search for PRs naming the cell, both HTTP 200. `"A(31,10,14)"` found 1 result and `"A(31,10,17)"` found the same 1 result: PR #1278, open, "[claim] constant-weight-codes: A(31,10,14) >= 1771 (table 1539)". That is 1771, which is less than 1777, and README.md says it is the same contributor's earlier code.
- Listing the pulls through the API (state=all, 100 per page): pages 1–11 returned HTTP 200 and covered PRs #153–#1307. The only title naming this cell is #1278. Page 12 returned **HTTP 403** ("API rate limit exceeded"), so I stopped there as the review rules require. The search results above cover the whole repository, which includes PRs below #153.
- No claim in the repository has a value of 1777 or more for this cell.

## 4. Codes derived from neighbouring cells (required)

Each hosted file was downloaded once (all HTTP 200) and expanded and verified by my script (my scratch folder: derive.py, output in derive.out):

| file | sha256 (first 16) | verified |
|---|---|---|
| a30.10.14.1467H | b42a6a0689f59a48 | n=30 w=14 M=1467 d=10 |
| a30.10.13.945H | d095c546a54d248d | n=30 w=13 M=945 d=10 |
| i32.14 (orbit form, group order 465) | 7c0a1fda8707182e | n=32 w=14 M=2325 d=10 |
| i32.15 (orbit form, group order 465) | 855011eadc99aa53 | n=32 w=15 M=2635 d=10 |

The orbit files only give the stated sizes and distance 10 when the rightmost character is read as coordinate 0. I probed both readings: the other one gives M=2325 with d=6, and M=4185 with d=2.

Output of derive.py:

```
lengthen (30,10,14)+0 -> 1467
lengthen (30,10,13)+1 -> 945
shorten i32.14 keep 0: best coord 31 -> 1395 (counts min 1305 max 1395); shortened code verified n=31 w=14 min_distance=10
shorten i32.15 keep 1: best coord 31 -> 1395 (counts min 1230 max 1395); shortened code verified n=31 w=14 min_distance=10
```

The complement routes give nothing new. Shortening the complement of a (32,10,15) code at a 0 is the same as keeping the 1s of the original code. The mirror (30,10,17) of (30,10,13) is the same code up to complement. **The largest derived value is 1467**, below both 1777 and the table's 1771.

## Problems found

None that affect novelty. One limit on what I checked: the PR listing stopped at page 12 with HTTP 403 (rate limit). The repository-wide GitHub search covers this gap.

## Reasoning

M = 1777 beats every value I found for this cell:

- the live table's lower bound, 1771 (Mea), checked on the page fetched 2026-12-01T03:35:43Z;
- Echols, 1539;
- Lysenstoen and the newer arXiv papers, which list no value;
- the V3R1T4S repository, whose highest value is 1771 (PR #1278);
- codes derived from neighbouring hosted cells, at most 1467.

It does not exceed the upper bound of 13519.

pass: true
