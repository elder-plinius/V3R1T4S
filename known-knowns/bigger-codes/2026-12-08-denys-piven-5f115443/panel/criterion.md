# CRITERION verdict: constant-weight-codes, cell A(28,8,10)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim packages, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Tue Dec  8 07:07:16 UTC 2026

## 1. Criterion clauses
Verbatim (bank/targets.json, id constant-weight-codes, success_criterion): "Success means an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER (direction: max) than the lower bound shown at verification time in the (n,d,w) cell of https://aeb.win.tue.nl/codes/Andw.html (also checking the mirror cell A(n,d,n-w)), and also strictly greater than any value for that cell in arXiv:2608.13906 (Echols, 124 improved cells), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper. M must not exceed the tabulated upper bound; exceeding it means a bug."

Split for this cell (n=28, d=8, w=10, M=2177): C1 explicit list; C2 distinct; C3 length 28; C4 weight 10; C5 pairwise distance >= 8 (d even); C6 M > live lower bound of A(28,8,10) and of its mirror A(28,8,18); C7 M > any arXiv value for the cell; C8 M <= tabulated upper bound.

## 2. Own checker output
Checker: a C program written by me for this review (not part of the package; independent of the package's check_cw.py; compiled `cc -O3`). Reads the object, skips '#' lines, requires length n and alphabet {0,1}, builds a 32-bit integer per word, checks popcount == w, sorts to find duplicates, then popcount(x^y) for ALL 2368576 pairs (no sampling) and prints the histogram. Run: `./chk A-28-8-10-2177words.txt 28 10 8`.
```
M=2177 badlines/badweight=0 dups=0 mindist=8 hist: 8:235692 10:225980 12:801860 14:624633 16:360314 18:110814 20:9283
sha256 5f115443435946756e5d1df040537dd5e9234dea790d45537d93e58e642b628a
```
Result: M=2177, wrong-length/alphabet/weight violations 0, duplicates 0, minimum distance 8 (sum of histogram = 2368576 = M(M-1)/2, so every pair was counted).

## 3. Live table
Fetched once with plain `curl -sS -D hdr.txt -o Andw.html https://aeb.win.tue.nl/codes/Andw.html` on 2026-12-08, started 07:02:00 UTC (`date -u` before and after: 07:02:00 / 07:02:01). HTTP/2 200, Content-Length 131793, Last-Modified Mon, 07 Dec 2026 21:39:50 GMT, ETag "202d1-6621210caa598", sha256 of the page 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596. Identical to RECORD.md (fetched 06:52:24 UTC): same sha256, Last-Modified, ETag and length.
Cell extracted by my own parser (section 'Bounds on A(n,8,w)', row n=28, column w=10, first table of the section): `<a href="cwc/d8/a28.8.10.2167H">2167</a><sup>Sma</sup>-7016<sup>S</sup>` -> lower bound **2167**, upper bound 7016. RECORD.md and INDEX.csv give table_value 2167: match.
Mirror A(28,8,18): mirror w=18 > n/2 is not printed in the table (the table lists w <= n/2 only); mirror value equals the listed cell by complement symmetry, so no separate lower bound exists.

## 4. arXiv values
Read: abstract pages of arXiv:2608.13906 (Echols; 124 new constructions, no cell values in abstract; full-text HTML Table 1 parsed, all rows with d in {6,8,10,12,14}, none with d=4) and arXiv:2607.19550 (Lysenstoen; abstract: A(23,6,10)>=2979, A(24,6,10)>=4214, A(23,6,11)>=3539, A(24,6,8)>=1855; full text notes polished live values 2981, 3550, 1857, 4216). Newer papers found through the arXiv search listing (query 'constant weight codes', newest first, first result page only; the arXiv export API returned an empty body): 2610.24025 (eight d=6 cells, n=27..29, full text grepped), 2611.24958 (thirteen cyclic-orbit codes incl. d=4 table, full text grepped), 2610.10973 and 2612.10234 (abstracts only, asymptotic/theory, no cell values).
This cell: 2608.13906 (Echols) Table 1 row: n=28, d=8, w=10, prior 2067, new 2103, gain +36. 2177 > 2103 (and > the live 2167). Lysenstoen 2607.19550 has no d=8 value.
Coverage statement: I checked only the papers listed above; a paper not on the first search page, or a value only inside a PDF figure/attachment, could not be checked.

## 5. Statements in the package
- sha256 prefix in README (`5f115443...`) matches my sha256 of the object (5f11544343594675...).
- INDEX.csv: target_id, cell A(28;8;10), value 2177, table_value 2167, sha256 all agree with the object, my live-table cell and RECORD.md; table_fetched_utc 2026-12-08T06:52:24Z (RECORD.md) vs my fetch 07:02 UTC: same page (Last-Modified, ETag, Content-Length, sha256 identical).
- README 'margin of ...' and the lower bound 2167 agree with my numbers.
- 'shares 1953 of its 2177 words with the start code': recomputed from PR #1346 object/A-28-8-10-2175words.txt: 1953 common words (exact match).
- Public value compared against: PR #1346 (TheBenMeadows, open, title A(28,8,10) >= 2175); my fetch of the PR's object file confirms the start-code size 2175 and the README's 'Compared to' row; the PR state in the README matches gh (checked 2026-12-08).
- Upper bound 7016 in README equals the live table's upper bound for the cell (my extraction).
- '## What' paragraph: it says the object is 2177 distinct words, length 28, weight 10, min distance 8, exceeds the live lower bound 2167, does not exceed the upper bound 7016 and exceeds the PR value. Every part is confirmed by my checker/extraction; it says 'as recorded in RECORD.md ... fetched at 2026-12-08T06:52:24Z', i.e. scoped to that fetch, and does not claim publication in the table, optimality, or novelty beyond the fetched sources. It is exactly as strong as the evidence.
- 'Not claimed' list: consistent with the evidence (not optimal, only this cell and its complement, not a new method, not byte-reproducible, not yet in the table). No overstatement found.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list of M words | yes | object/A-28-8-10-2177words.txt: 2177 word lines, one per line, 0/1 strings; first line is a '#' comment |
| C2 distinct | yes | duplicates found by sort: 0 |
| C3 length n=28 | yes | my checker: lines with wrong length or non-0/1 characters or wrong weight: 0 |
| C4 weight w=10 | yes | same count (weight checked in the same pass): 0 violations |
| C5 pairwise distance >= d=8, d even | yes | all 2368576 pairs checked, minimum distance 8, histogram has only even distances; d=8 is even |
| C6 M > live lower bound of cell and mirror | yes | M=2177 > 2167 (live cell, fetched 2026-12-08T07:02:00Z); mirror: mirror w=18 > n/2 is not printed in the table (the table lists w <= n/2 only); mirror value equals the listed cell by complement symmetry, so no separate lower bound exists |
| C7 M > arXiv values for the cell | yes | see section 4: M=2177 exceeds every value I found; coverage = the papers listed in section 4 only |
| C8 M <= tabulated upper bound | yes | M=2177 <= 7016 (live table upper bound for the cell) |

Overall: all clauses met for A(28,8,10) with M=2177 vs live lower bound 2167 (margin 10).

pass: true
