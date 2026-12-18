# CRITERION verdict: constant-weight-codes, cell A(25,6,12)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim packages, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Tue Dec  8 07:07:16 UTC 2026

## 1. Criterion clauses
Verbatim (bank/targets.json, id constant-weight-codes, success_criterion): "Success means an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER (direction: max) than the lower bound shown at verification time in the (n,d,w) cell of https://aeb.win.tue.nl/codes/Andw.html (also checking the mirror cell A(n,d,n-w)), and also strictly greater than any value for that cell in arXiv:2608.13906 (Echols, 124 improved cells), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper. M must not exceed the tabulated upper bound; exceeding it means a bug."

Split for this cell (n=25, d=6, w=12, M=9915): C1 explicit list; C2 distinct; C3 length 25; C4 weight 12; C5 pairwise distance >= 6 (d even); C6 M > live lower bound of A(25,6,12) and of its mirror A(25,6,13); C7 M > any arXiv value for the cell; C8 M <= tabulated upper bound.

## 2. Own checker output
Checker: a C program written by me for this review (not part of the package; independent of the package's check_cw.py; compiled `cc -O3`). Reads the object, skips '#' lines, requires length n and alphabet {0,1}, builds a 32-bit integer per word, checks popcount == w, sorts to find duplicates, then popcount(x^y) for ALL 49148655 pairs (no sampling) and prints the histogram. Run: `./chk A-25-6-12-9915words.txt 25 12 6`.
```
M=9915 badlines/badweight=0 dups=0 mindist=6 hist: 6:712042 8:3281831 10:9510595 12:15188576 14:12768298 16:5982728 18:1528276 20:163347 22:12893 24:69
sha256 9dd33b28f1346c7eb8b625f3600f63cb004fc43f0e4e8cfe1a52f7a223aeb033
```
Result: M=9915, wrong-length/alphabet/weight violations 0, duplicates 0, minimum distance 6 (sum of histogram = 49148655 = M(M-1)/2, so every pair was counted).

## 3. Live table
Fetched once with plain `curl -sS -D hdr.txt -o Andw.html https://aeb.win.tue.nl/codes/Andw.html` on 2026-12-08, started 07:02:00 UTC (`date -u` before and after: 07:02:00 / 07:02:01). HTTP/2 200, Content-Length 131793, Last-Modified Mon, 07 Dec 2026 21:39:50 GMT, ETag "202d1-6621210caa598", sha256 of the page 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596. Identical to RECORD.md (fetched 06:52:24 UTC): same sha256, Last-Modified, ETag and length.
Cell extracted by my own parser (section 'Bounds on A(n,6,w)', row n=25, column w=12, first table of the section): `<a href="cwc/d6/a25.6.12.9910H">9910</a><sup>Cha</sup>-30587` -> lower bound **9910**, upper bound 30587. RECORD.md and INDEX.csv give table_value 9910: match.
Mirror A(25,6,13): mirror w=13 > n/2 is not printed in the table (the table lists w <= n/2 only); mirror value equals the listed cell by complement symmetry, so no separate lower bound exists.

## 4. arXiv values
Read: abstract pages of arXiv:2608.13906 (Echols; 124 new constructions, no cell values in abstract; full-text HTML Table 1 parsed, all rows with d in {6,8,10,12,14}, none with d=4) and arXiv:2607.19550 (Lysenstoen; abstract: A(23,6,10)>=2979, A(24,6,10)>=4214, A(23,6,11)>=3539, A(24,6,8)>=1855; full text notes polished live values 2981, 3550, 1857, 4216). Newer papers found through the arXiv search listing (query 'constant weight codes', newest first, first result page only; the arXiv export API returned an empty body): 2610.24025 (eight d=6 cells, n=27..29, full text grepped), 2611.24958 (thirteen cyclic-orbit codes incl. d=4 table, full text grepped), 2610.10973 and 2612.10234 (abstracts only, asymptotic/theory, no cell values).
This cell: No value for this cell or its mirror in: 2608.13906 (abstract plus full-text Table 1: only d in {6,8,10,12,14}; in the n=22..28 range only rows (22,6,8),(28,8,6),(26,8,7),(28,8,7),(27,8,8),(26,8,9),(27,8,9),(28,8,9),(27,8,10),(28,8,10),(25,8,11),(26,8,11),(27,8,12)); 2607.19550 (cells (23,6,10),(24,6,10),(23,6,11),(24,6,8) only); 2610.24025 (abstract: n=27..29 d=6 cells; full-text grep for this cell and mirror: nothing); 2611.24958 (full-text grep: nothing).
Coverage statement: I checked only the papers listed above; a paper not on the first search page, or a value only inside a PDF figure/attachment, could not be checked.

## 5. Statements in the package
- sha256 prefix in README (`9dd33b28...`) matches my sha256 of the object (9dd33b28f1346c7e...).
- INDEX.csv: target_id, cell A(25;6;12), value 9915, table_value 9910, sha256 all agree with the object, my live-table cell and RECORD.md; table_fetched_utc 2026-12-08T06:52:24Z (RECORD.md) vs my fetch 07:02 UTC: same page (Last-Modified, ETag, Content-Length, sha256 identical).
- README 'margin of ...' and the lower bound 9910 agree with my numbers.
- 'shares 9653 of its 9915 words with the start code': recomputed from the table's record code file (URL given in README) fetched with curl: 9653 common words (exact match).
- 'Compared to' lists only Brouwer's table (no public PR value claimed); no other public value is asserted. I found no open or merged V3R1T4S PR for this cell with a larger value (title search, 2026-12-08).
- Upper bound 30587 in README equals the live table's upper bound for the cell (my extraction).
- '## What' paragraph: it says the object is 9915 distinct words, length 25, weight 12, min distance 6, exceeds the live lower bound 9910, does not exceed the upper bound 30587. Every part is confirmed by my checker/extraction; it says 'as recorded in RECORD.md ... fetched at 2026-12-08T06:52:24Z', i.e. scoped to that fetch, and does not claim publication in the table, optimality, or novelty beyond the fetched sources. It is exactly as strong as the evidence.
- 'Not claimed' list: consistent with the evidence (not optimal, only this cell and its complement, not a new method, not byte-reproducible, not yet in the table). No overstatement found.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list of M words | yes | object/A-25-6-12-9915words.txt: 9915 word lines, one per line, 0/1 strings; first line is a '#' comment |
| C2 distinct | yes | duplicates found by sort: 0 |
| C3 length n=25 | yes | my checker: lines with wrong length or non-0/1 characters or wrong weight: 0 |
| C4 weight w=12 | yes | same count (weight checked in the same pass): 0 violations |
| C5 pairwise distance >= d=6, d even | yes | all 49148655 pairs checked, minimum distance 6, histogram has only even distances; d=6 is even |
| C6 M > live lower bound of cell and mirror | yes | M=9915 > 9910 (live cell, fetched 2026-12-08T07:02:00Z); mirror: mirror w=13 > n/2 is not printed in the table (the table lists w <= n/2 only); mirror value equals the listed cell by complement symmetry, so no separate lower bound exists |
| C7 M > arXiv values for the cell | yes (no value found) | see section 4: no arXiv value for this cell found in the papers listed there; coverage limited to them |
| C8 M <= tabulated upper bound | yes | M=9915 <= 30587 (live table upper bound for the cell) |

Overall: all clauses met for A(25,6,12) with M=9915 vs live lower bound 9910 (margin 5).

pass: true
