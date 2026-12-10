# CRITERION verdict: constant-weight-codes, cell A(36,8,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim packages, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T08:58:14Z

## 1. Criterion clauses
Bank success criterion (verbatim): "Success means an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER (direction: max) than the lower bound shown at verification time in the (n,d,w) cell of https://aeb.win.tue.nl/codes/Andw.html (also checking the mirror cell A(n,d,n-w)), and also strictly greater than any value for that cell in arXiv:2608.13906 (Echols, 124 improved cells), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper. M must not exceed the tabulated upper bound; exceeding it means a bug."

Split for this cell (n=36, d=8, w=7):
- C1 explicit list of binary vectors: the object is a plain-text file of 775 lines after one # header line; format here: 0/1 format, one word per line of 36 characters (character i = coordinate i), preceded by one # comment line.
- C2 distinct.
- C3 length n = 36.
- C4 weight exactly w = 7.
- C5 all pairwise distances >= d = 8; d is even.
- C6 M > live lower bound of the cell A(36,8,7) and of the mirror A(36,8,29).
- C7 M > any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or newer arXiv papers.
- C8 M <= tabulated upper bound.

## 2. Own checker output
Own checker written from scratch in C (uint64_t words, __builtin_popcountll, cc -O3, run under taskpolicy -b); parses the object (skipping the # header line), checks length/positions, weight, distinctness (sort), and computes ALL 299,925 pairs with the full distance histogram. Object file sha256 (own computation): 57e1a759a242f5c53d9ec050dcbd0def4bd78ed043ddc0883dc58756d67dc3ea (equals INDEX.csv and the README prefix 57e1a759; file name A-36-8-7-775words.txt).
- words parsed: 775 (INDEX.csv value 775); lines rejected: 0; words with weight != 7: 0; duplicate words: 0
- pairs examined: 299925 (expected M(M-1)/2 = 299925); minimum distance: 8
- distance histogram (distance:count): 8:44296 10:78363 12:124415 14:52851
- result: CHECK_OK (wall time 0.04 s)
The package's own checker uses neighbourhood lookup instead of all pairs for codes above 2*10^8 pairs; mine is the exhaustive all-pairs route, so it is independent of that method.

## 3. Live table
Fetched once with plain curl on 2026-12-10T08:53:05Z (UTC); HTTP 200, Last-Modified Tue, 08 Dec 2026 21:24:43 GMT, Content-Length 132066, sha256 de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973 (byte-identical to the page the package fetched at 2026-12-10T08:44:40Z: same sha256, same Last-Modified and ETag).
- Section: h3 "Values of A(n,8,7)", cell n = 36, page source line 1912: `<td><a href="cwc/d8/a36.8.7.768H">768</a><sup>Lia</sup>-1620</td>`
- Live lower bound 768 (label Lia); upper bound in the cell: 1620 (printed in the cell).
- Mirror cell A(36,8,29): not listed in the page (the longer-code lists give only the small weight; the main tables stop at n <= 28). Nothing to compare; by complement the same code gives A(36,8,29) >= 775.
- Equals RECORD.md: cell text on that line is identical to the one quoted in RECORD.md; lower bound 768, label Lia.
- M = 775 > 768: margin 7.
- C8: M = 775 <= tabulated upper bound 1620.

## 4. arXiv values
arXiv:2608.13906 (read abstract; the full HTML text was also read): its Table 1 has the row n=36, d=8, w=7: prior 730, new 754 (+24). 754 < 775, so M exceeds it (the live cell 768 is already above it). arXiv:2611.24958 (abstract and its Table 1, 13 cells): no row for this cell. arXiv:2608.13906 (Echols): abstract page read (124 improved cells, no per-cell values in the abstract); the full HTML text was also read, and its Table 1 (as printed in the HTML text; I did not count the rows) has the row n=36,d=8,w=7 quoted above (not a row of a different cell). arXiv:2607.19550 (Lysenstoen): abstract read; it names only A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8), none of which is this cell; the full text was not extracted (could not check the paper body). arXiv:2611.24958 (thirteen codes, d=4 w=5 etc.): abstract and full HTML text read; its Table 1 lists n = 16, 20, 25, 29, 29, 36, 38, 39, 44, 54, 55, 60, 62 and no row for this cell. Another arXiv search (export API, constant-weight, sorted by date, up to 2026-12-08) found no further constant weight code paper with values for this cell (the only related hit, 2612.10234, is asymptotic). The search is not exhaustive (could not check beyond that).

## 5. Statements in the package
- README "## What": claims (a) 775 distinct words, length 36, weight 7, min distance 8; (b) exceeds the lower bound 768; (c) does not exceed the upper bound 1620, "of the cell as recorded in RECORD.md from the table fetched at 2026-12-10T08:44:40Z"; (d) mirror by complement is stated as "at least", not as a table fact. All of (a)-(d) match my checks and my own table read. The scope is exactly as strong as the evidence. It makes no claim about arXiv papers.
- Margin 7 and M 775, sha256 prefix 57e1a759: correct. Label Lia: correct. "Compared to" row: lower bound 768, upper 1620, Last-Modified, fetch time: correct. "Not claimed" list: no overstatement (not optimal; only this cell and its complement; not a new method; not byte-for-byte reproducible; not yet in the table).
- Count of words shared with the start code (README): I fetched the start code from the table link in RECORD.md and recomputed the overlap: the object shares 732 of its 775 words with the 768-word start code; the README states 732: matches.
- Checker description (README/RUN_IT_YOURSELF): says that above 2*10^8 pairs it uses distance-neighbourhood lookup plus a second shared-subset route rather than all pairs; honest. Not rerun by me; my own all-pairs check agrees with its verdict.
- INDEX.csv: cell A(36;8;7), value 775 (= word count), table_value 768 (= live lower bound), fetched 2026-12-10T08:44:40Z, file name and sha256 match the object.
- SHA256SUMS: regenerated by the packager after this verdict (see gate.md); the object and INDEX.csv lines are the ones checked above.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 0/1 words, one per line; 775 lines |
| C2 distinct | yes | own checker: duplicates 0 |
| C3 length 36 | yes | own checker: 0 rejected lines, all positions < 36 / all lines 36 characters |
| C4 weight 7 | yes | own checker: wrong-weight 0 |
| C5 distance >= 8, d even | yes | all 299925 pairs, minimum distance 8; d = 8 is even |
| C6 M > live lower bound and mirror | yes | 775 > 768 (margin 7) live cell Lia; mirror A(36,8,29) not listed |
| C7 M > arXiv values | yes | 754 (2608.13906) < 775 |
| C8 M <= upper bound | yes | 775 <= 1620 tabulated |

pass: true
