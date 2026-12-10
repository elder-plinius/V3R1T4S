# CRITERION verdict: constant-weight-codes, cell A(31,8,6)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Thu Dec 10 21:47:31 UTC 2026

## 1. Criterion clauses
- C1 explicit list of M words: object/A-31-8-6-165words.txt, one word per line, after one `#` description line.
- C2 distinct.
- C3 length n = 31, character i = coordinate i.
- C4 weight w = 6 for every word.
- C5 all pairwise distances >= d = 8, d even.
- C6 M strictly greater than the live lower bound of A(31,8,6) and of the mirror cell A(31,8,25).
- C7 M strictly greater than any value for the cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= the tabulated upper bound. The list "Values of A(n,8,6)" prints the range 161-217 in the cell, so the upper bound 217 is a tabulated value.

## 2. Own checker output
Own checker in C (uint64_t, __builtin_popcountll, cc -O3, all pairs, no sampling), run on the object file:
```
lines 166 comment 1 words 165 badlen 0 badchar 0 badweight 0
distinct 165 (duplicates 0)
pairs 13530 min_distance 8 histogram: 8:5526 10:4304 12:3700
odd-distance pairs 0
```
- Every non-comment line has exactly 31 characters, all 0/1; every word has weight 6.
- sha256 of the object: 0de2938f95fc4099f83c771b7ef78963af5df1f7877f27cb01fd68264ae5d9af (equals INDEX.csv and the README prefix 0de2938f).
- The histogram equals the one in RUN_IT_YOURSELF.md and RECEIPTS.md.
- Start code: downloaded https://aeb.win.tue.nl/codes/cwc/d8/a31.8.6.161 (161 lines of 31 characters 0/1, all weight 6). It shares 122 words with the object, as claimed.
- Smoke test: hunt3 built from the package's hunt3.c; `./hunt3 31 8 6 start.txt out.txt 30 1` from the start code written as hex words (bit i = coordinate i). It printed `start 161 best 165 iters 2880` (165 reached about 10 s into the run); out.txt, converted to 0/1 and checked with my checker, has 165 distinct weight-6 words, minimum distance 8. So the claimed 165 was reproduced from the stated start (a different word set: histogram 8:5524 10:4306 12:3700; the search is not byte-reproducible, as the package says).

## 3. Live table
- Fetched once with plain curl on 2026-12-10T21:42:45Z (this fetch was made once and is reported by this verdict as its own): HTTP 200, Last-Modified Thu, 10 Dec 2026 20:15:31 GMT, ETag "204f0-6624d3cc1f161", Content-Length 132336, sha256 of the page 8897f688fed959b653bf565e7fa7c394aef6e9705cc77224d1993ceee261c5ed.
- This sha256, Last-Modified, ETag and length are identical to what the package's RECORD.md records for its fetch (2026-12-10T21:29:22Z), so the page had not changed between the two fetches.
- The cell is in the list under h3 "Values of A(n,8,6)" (page line 1810), at n = 31 (page line 1820): `<td><a href="cwc/d8/a31.8.6.161">161</a><sup>Šim</sup>-217</td>`. Lower bound 161 (label Šim), upper bound 217 as printed. The link is the code the package uses as start.
- Mirror cell A(31,8,25): not on the page (the main d = 8 table stops at n = 26 and no list covers w = 25).
- Label text on the page: "Šim: Filip Šimerda, emails 2026-12-06, shows A(24,10,9) >= 60, and email 2026-12-07 with 7 new codes." as quoted in the package.
- M = 165 > 161 (margin 4), as claimed.

## 4. arXiv values
- arXiv:2608.13906 (Echols, 124 improved cells): read the abstract page and the HTML text including Table 1 (all 124 rows, columns n d w prior new gain). Table 1 has no row for (31,8,6); the nearest rows are (31,8,7) 463 -> 475 and (31,8,8) 1330 -> 1352, different weights.
- arXiv:2607.19550 (Lysenstoen): read the abstract page and the HTML text. It treats A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8) (d = 6) only; no value for A(31,8,6).
- Newer papers: I listed recent arXiv constant-weight code papers through the arXiv API (sorted by submission date, latest 2026-12-08) and read abstracts or text of 2611.24958 (thirteen improved codes; Table 1 read: rows (16,4,7), (20,4,5), (25,4,6), (29,4,5), (29,6,5), (36,4,5), (38,4,5), (39,4,5), (44,4,5), (54,4,5), (55,4,5), (60,4,5), (62,4,5)), 2610.24025 (d = 6 cells, abstract), 2611.03682 (kissing numbers in dimensions 32-39, abstract), 2612.10234 (asymptotic, abstract). 2611.24958 and 2610.24025 do not concern d = 8; none of the others mentions A(31,8,6).
- Coverage: abstract pages and HTML text only (no PDFs); the arXiv API listing is a keyword search, so a newer paper that does not use the words "constant weight" in its abstract could have been missed. No value for this cell was found in any paper read.

## 5. Statements in the package
- README "## What": every statement is backed by my run: 165 distinct words, length 31, weight 6, minimum distance 8, above the table's 161 and not above the tabulated 217, table fetched 2026-12-10T21:29:22Z (my fetch shows the identical page). It is exactly as strong as the evidence.
- "so also A(31,8,25) at least 165 by complement": true by complement; that cell is not on the page.
- "margin of 4 words": correct. "shares 122 of its 165 words with the start code": confirmed.
- Pair count 13,530 = 165*164/2 and the histogram: confirmed. Route-2 count 3300 = 165 * C(6,3) = 165 * 20, consistent with the "no 3-subset of ones occurs in two words" statement (d = 8, w = 6: distance < 8 exactly when two words share at least 3 ones).
- Description of the checker (check_cw.py docstring and README): matches the code. It strips each line, so trailing blanks would be tolerated; the object has none.
- "Compared to" and RECORD.md: lower bound 161, upper 217, Last-Modified, fetch time, page sha256, quote of the cell (line 1820) and label all match the live page.
- "Not claimed" list: accurate, including "the upper bound is 217" and non-reproducibility.
- Construction paragraph and HOW_WE_FOUND_IT.md: "slices of 300 seconds ... sizes 161 -> 165" matches the log (2 slices, 301 s each, first +4, second +0). My 30 s run from the same start reached 165 in about 10 s, so the claim is plausible and reproducible in effect.
- INDEX.csv: cell A(31;8;6), value 165, table_value 161, fetched time, file, sha256: all agree with the object and RECORD.md.
- Folder contents: no defect found.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 165 explicit words in the object file |
| C2 distinct | yes | own checker: distinct 165, duplicates 0 |
| C3 length 31 | yes | all 165 lines have exactly 31 characters 0/1 |
| C4 weight 6 | yes | badweight 0 |
| C5 distance >= 8, d even | yes | all 13530 pairs, minimum 8, no odd-distance pair |
| C6 M > live lower bound and mirror | yes | 165 > 161 (live page, label Šim); mirror A(31,8,25) not listed |
| C7 M > arXiv values | yes | no value for this cell in 2608.13906, 2607.19550 or the newer papers read; coverage stated in section 4 |
| C8 M <= upper bound | yes | tabulated upper bound 217 in the cell; 165 <= 217 |

pass: true
