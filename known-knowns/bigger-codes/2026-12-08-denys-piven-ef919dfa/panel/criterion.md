# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim packages, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: Tue Dec  8 07:07:16 UTC 2026

## 1. Criterion clauses
Verbatim (bank/targets.json, id constant-weight-codes, success_criterion): "Success means an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER (direction: max) than the lower bound shown at verification time in the (n,d,w) cell of https://aeb.win.tue.nl/codes/Andw.html (also checking the mirror cell A(n,d,n-w)), and also strictly greater than any value for that cell in arXiv:2608.13906 (Echols, 124 improved cells), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper. M must not exceed the tabulated upper bound; exceeding it means a bug."

Split for this cell (n=26, d=6, w=11, M=12723): C1 explicit list; C2 distinct; C3 length 26; C4 weight 11; C5 pairwise distance >= 6 (d even); C6 M > live lower bound of A(26,6,11) and of its mirror A(26,6,15); C7 M > any arXiv value for the cell; C8 M <= tabulated upper bound.

## 2. Own checker output
Checker: a C program written by me for this review (not part of the package; independent of the package's check_cw.py; compiled `cc -O3`). Reads the object, skips '#' lines, requires length n and alphabet {0,1}, builds a 32-bit integer per word, checks popcount == w, sorts to find duplicates, then popcount(x^y) for ALL 80931003 pairs (no sampling) and prints the histogram. Run: `./chk A-26-6-11-12723words.txt 26 11 6`.
```
M=12723 badlines/badweight=0 dups=0 mindist=6 hist: 6:984595 8:4576009 10:14679142 12:24414836 14:21980740 16:11127661 18:2809235 20:345135 22:13650
sha256 ef919dfaa8d85c3fa0b22c2470f963f786440ceee53fb82f0d1d1b8e6131254e
```
Result: M=12723, wrong-length/alphabet/weight violations 0, duplicates 0, minimum distance 6 (sum of histogram = 80931003 = M(M-1)/2, so every pair was counted).

## 3. Live table
Fetched once with plain `curl -sS -D hdr.txt -o Andw.html https://aeb.win.tue.nl/codes/Andw.html` on 2026-12-08, started 07:02:00 UTC (`date -u` before and after: 07:02:00 / 07:02:01). HTTP/2 200, Content-Length 131793, Last-Modified Mon, 07 Dec 2026 21:39:50 GMT, ETag "202d1-6621210caa598", sha256 of the page 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596. Identical to RECORD.md (fetched 06:52:24 UTC): same sha256, Last-Modified, ETag and length.
Cell extracted by my own parser (section 'Bounds on A(n,6,w)', row n=26, column w=11, first table of the section): `<a href="cwc/d6/a26.6.11.12504H">12504</a><sup>Mea</sup>-42017<sup>Mo</sup>` -> lower bound **12504**, upper bound 42017. RECORD.md and INDEX.csv give table_value 12504: match.
Mirror A(26,6,15): mirror w=15 > n/2 is not printed in the table (the table lists w <= n/2 only); mirror value equals the listed cell by complement symmetry, so no separate lower bound exists.

## 4. arXiv values
Read: abstract pages of arXiv:2608.13906 (Echols; 124 new constructions, no cell values in abstract; full-text HTML Table 1 parsed, all rows with d in {6,8,10,12,14}, none with d=4) and arXiv:2607.19550 (Lysenstoen; abstract: A(23,6,10)>=2979, A(24,6,10)>=4214, A(23,6,11)>=3539, A(24,6,8)>=1855; full text notes polished live values 2981, 3550, 1857, 4216). Newer papers found through the arXiv search listing (query 'constant weight codes', newest first, first result page only; the arXiv export API returned an empty body): 2610.24025 (eight d=6 cells, n=27..29, full text grepped), 2611.24958 (thirteen cyclic-orbit codes incl. d=4 table, full text grepped), 2610.10973 and 2612.10234 (abstracts only, asymptotic/theory, no cell values).
This cell: No value for this cell or its mirror in: 2608.13906 (abstract plus full-text Table 1: only d in {6,8,10,12,14}; in the n=22..28 range only rows (22,6,8),(28,8,6),(26,8,7),(28,8,7),(27,8,8),(26,8,9),(27,8,9),(28,8,9),(27,8,10),(28,8,10),(25,8,11),(26,8,11),(27,8,12)); 2607.19550 (cells (23,6,10),(24,6,10),(23,6,11),(24,6,8) only); 2610.24025 (abstract: n=27..29 d=6 cells; full-text grep for this cell and mirror: nothing); 2611.24958 (full-text grep: nothing).
Coverage statement: I checked only the papers listed above; a paper not on the first search page, or a value only inside a PDF figure/attachment, could not be checked.

## 5. Statements in the package
- sha256 prefix in README (`ef919dfa...`) matches my sha256 of the object (ef919dfaa8d85c3f...).
- INDEX.csv: target_id, cell A(26;6;11), value 12723, table_value 12504, sha256 all agree with the object, my live-table cell and RECORD.md; table_fetched_utc 2026-12-08T06:52:24Z (RECORD.md) vs my fetch 07:02 UTC: same page (Last-Modified, ETag, Content-Length, sha256 identical).
- README 'margin of ...' and the lower bound 12504 agree with my numbers.
- 'shares 9594 of its 12723 words with the start code': recomputed from github.com/DenysPiven/constant-weight-codes @aa65193 codes/d6/a26.6.11.12548.txt: 9594 common words (exact match).
- Public value compared against: PR #1364 (DenysPiven, open, title A(26,6,11) >= 12544); repo file 12548 words; my fetch of the PR's object file confirms the start-code size 12548 and the README's 'Compared to' row; the PR state in the README matches gh (checked 2026-12-08).
- Overstatement/sloppiness: the '## What' sentence contains an unbalanced parenthesis ('pull request #1364 (open, and exceeds the value 12548 in constant-weight-codes repository.') and the package says PR #1364 is both 'open, to be closed' and 'closed in favour of this package'; gh shows #1364 OPEN. The start code (12548) is the author's own unpublished-in-table code, not the live table value; it is labelled as such. Margins versus the table: 12723-12504 = 219; README quotes the margin 175 over the author's own 12548, which is stated.
- Upper bound 42017 in README equals the live table's upper bound for the cell (my extraction).
- '## What' paragraph: it says the object is 12723 distinct words, length 26, weight 11, min distance 6, exceeds the live lower bound 12504, does not exceed the upper bound 42017 and exceeds the PR value. Every part is confirmed by my checker/extraction; it says 'as recorded in RECORD.md ... fetched at 2026-12-08T06:52:24Z', i.e. scoped to that fetch, and does not claim publication in the table, optimality, or novelty beyond the fetched sources. It is exactly as strong as the evidence.
- 'Not claimed' list: consistent with the evidence (not optimal, only this cell and its complement, not a new method, not byte-reproducible, not yet in the table). No overstatement found.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list of M words | yes | object/A-26-6-11-12723words.txt: 12723 word lines, one per line, 0/1 strings; first line is a '#' comment |
| C2 distinct | yes | duplicates found by sort: 0 |
| C3 length n=26 | yes | my checker: lines with wrong length or non-0/1 characters or wrong weight: 0 |
| C4 weight w=11 | yes | same count (weight checked in the same pass): 0 violations |
| C5 pairwise distance >= d=6, d even | yes | all 80931003 pairs checked, minimum distance 6, histogram has only even distances; d=6 is even |
| C6 M > live lower bound of cell and mirror | yes | M=12723 > 12504 (live cell, fetched 2026-12-08T07:02:00Z); mirror: mirror w=15 > n/2 is not printed in the table (the table lists w <= n/2 only); mirror value equals the listed cell by complement symmetry, so no separate lower bound exists |
| C7 M > arXiv values for the cell | yes (no value found) | see section 4: no arXiv value for this cell found in the papers listed there; coverage limited to them |
| C8 M <= tabulated upper bound | yes | M=12723 <= 42017 (live table upper bound for the cell) |

Overall: all clauses met for A(26,6,11) with M=12723 vs live lower bound 12504 (margin 219).

pass: true
