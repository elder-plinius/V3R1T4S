# CRITERION verdict: constant-weight-codes, cell A(51,6,6)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim packages, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T08:58:14Z

## 1. Criterion clauses
Bank success criterion (verbatim): "Success means an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER (direction: max) than the lower bound shown at verification time in the (n,d,w) cell of https://aeb.win.tue.nl/codes/Andw.html (also checking the mirror cell A(n,d,n-w)), and also strictly greater than any value for that cell in arXiv:2608.13906 (Echols, 124 improved cells), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper. M must not exceed the tabulated upper bound; exceeding it means a bug."

Split for this cell (n=51, d=6, w=6):
- C1 explicit list of binary vectors: the object is a plain-text file of 11865 lines after one # header line; format here: 0/1 format, one word per line of 51 characters (character i = coordinate i), preceded by one # comment line.
- C2 distinct.
- C3 length n = 51.
- C4 weight exactly w = 6.
- C5 all pairwise distances >= d = 6; d is even.
- C6 M > live lower bound of the cell A(51,6,6) and of the mirror A(51,6,45).
- C7 M > any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or newer arXiv papers.
- C8 M <= tabulated upper bound.

## 2. Own checker output
Own checker written from scratch in C (uint64_t words, __builtin_popcountll, cc -O3, run under taskpolicy -b); parses the object (skipping the # header line), checks length/positions, weight, distinctness (sort), and computes ALL 70,383,180 pairs with the full distance histogram. Object file sha256 (own computation): f1496fa5622f2a66f155627ad0309ef795573dcec3de86e9dacc6d9c2d058389 (equals INDEX.csv and the README prefix f1496fa5; file name A-51-6-6-11865words.txt).
- words parsed: 11865 (INDEX.csv value 11865); lines rejected: 0; words with weight != 6: 0; duplicate words: 0
- pairs examined: 70383180 (expected M(M-1)/2 = 70383180); minimum distance: 6
- distance histogram (distance:count): 6:1259779 8:8635511 10:28752548 12:31735342
- result: CHECK_OK (wall time 0.69 s)
The package's own checker uses neighbourhood lookup instead of all pairs for codes above 2*10^8 pairs; mine is the exhaustive all-pairs route, so it is independent of that method.

## 3. Live table
Fetched once with plain curl on 2026-12-10T08:53:05Z (UTC); HTTP 200, Last-Modified Tue, 08 Dec 2026 21:24:43 GMT, Content-Length 132066, sha256 de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973 (byte-identical to the page the package fetched at 2026-12-10T08:44:40Z: same sha256, same Last-Modified and ETag).
- Section: h3 "Values of A(n,6,6)", cell n = 51, page source line 1386: `<td><a href="cwc/d6/a51.6.6.11864H">11864</a><sup>Sma</sup>-16660</td>`
- Live lower bound 11864 (label Sma); upper bound in the cell: 16660 (printed in the cell).
- Mirror cell A(51,6,45): not listed in the page (the longer-code lists give only the small weight; the main tables stop at n <= 28). Nothing to compare; by complement the same code gives A(51,6,45) >= 11865.
- Equals RECORD.md: cell text on that line is identical to the one quoted in RECORD.md; lower bound 11864, label Sma.
- M = 11865 > 11864: margin 1.
- C8: M = 11865 <= tabulated upper bound 16660.

## 4. arXiv values
arXiv:2608.13906 (Echols): abstract page read (124 improved cells, no per-cell values in the abstract); the full HTML text was also read, and its Table 1 (as printed in the HTML text; I did not count the rows) has no row for A(51,6,6). arXiv:2607.19550 (Lysenstoen): abstract read; it names only A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8), none of which is this cell; the full text was not extracted (could not check the paper body). arXiv:2611.24958 (thirteen codes, d=4 w=5 etc.): abstract and full HTML text read; its Table 1 lists n = 16, 20, 25, 29, 29, 36, 38, 39, 44, 54, 55, 60, 62 and no row for this cell. Another arXiv search (export API, constant-weight, sorted by date, up to 2026-12-08) found no further constant weight code paper with values for this cell (the only related hit, 2612.10234, is asymptotic). The search is not exhaustive (could not check beyond that).

## 5. Statements in the package
- README "## What": claims (a) 11865 distinct words, length 51, weight 6, min distance 6; (b) exceeds the lower bound 11864; (c) does not exceed the upper bound 16660, "of the cell as recorded in RECORD.md from the table fetched at 2026-12-10T08:44:40Z"; (d) mirror by complement is stated as "at least", not as a table fact. All of (a)-(d) match my checks and my own table read. The scope is exactly as strong as the evidence. It makes no claim about arXiv papers.
- Margin 1 and M 11865, sha256 prefix f1496fa5: correct. Label Sma: correct. "Compared to" row: lower bound 11864, upper 16660, Last-Modified, fetch time: correct. "Not claimed" list: no overstatement (not optimal; only this cell and its complement; not a new method; not byte-for-byte reproducible; not yet in the table).
- Count of words shared with the start code (README): I fetched the start code from the table link in RECORD.md and recomputed the overlap: the object shares 11620 of its 11865 words with the 11864-word start code; the README states 11620: matches.
- Checker description (README/RUN_IT_YOURSELF): says that above 2*10^8 pairs it uses distance-neighbourhood lookup plus a second shared-subset route rather than all pairs; honest. Not rerun by me; my own all-pairs check agrees with its verdict.
- INDEX.csv: cell A(51;6;6), value 11865 (= word count), table_value 11864 (= live lower bound), fetched 2026-12-10T08:44:40Z, file name and sha256 match the object.
- SHA256SUMS: regenerated by the packager after this verdict (see gate.md); the object and INDEX.csv lines are the ones checked above.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 0/1 words, one per line; 11865 lines |
| C2 distinct | yes | own checker: duplicates 0 |
| C3 length 51 | yes | own checker: 0 rejected lines, all positions < 51 / all lines 51 characters |
| C4 weight 6 | yes | own checker: wrong-weight 0 |
| C5 distance >= 6, d even | yes | all 70383180 pairs, minimum distance 6; d = 6 is even |
| C6 M > live lower bound and mirror | yes | 11865 > 11864 (margin 1) live cell Sma; mirror A(51,6,45) not listed |
| C7 M > arXiv values | yes | no value for this cell in 2608.13906 Table 1 / 2611.24958 Table 1; 2607.19550 abstract names other cells (paper body not read) |
| C8 M <= upper bound | yes | 11865 <= 16660 tabulated |

pass: true
