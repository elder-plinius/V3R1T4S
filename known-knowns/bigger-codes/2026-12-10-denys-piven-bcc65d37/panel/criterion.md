# CRITERION verdict: constant-weight-codes, cell A(40,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim packages, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T08:58:14Z

## 1. Criterion clauses
Bank success criterion (verbatim): "Success means an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER (direction: max) than the lower bound shown at verification time in the (n,d,w) cell of https://aeb.win.tue.nl/codes/Andw.html (also checking the mirror cell A(n,d,n-w)), and also strictly greater than any value for that cell in arXiv:2608.13906 (Echols, 124 improved cells), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper. M must not exceed the tabulated upper bound; exceeding it means a bug."

Split for this cell (n=40, d=4, w=5):
- C1 explicit list of binary vectors: the object is a plain-text file of 17504 lines after one # header line; format here: 0/1 format, one word per line of 40 characters (character i = coordinate i), preceded by one # comment line.
- C2 distinct.
- C3 length n = 40.
- C4 weight exactly w = 5.
- C5 all pairwise distances >= d = 4; d is even.
- C6 M > live lower bound of the cell A(40,4,5) and of the mirror A(40,4,35).
- C7 M > any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or newer arXiv papers.
- C8 M <= tabulated upper bound.

## 2. Own checker output
Own checker written from scratch in C (uint64_t words, __builtin_popcountll, cc -O3, run under taskpolicy -b); parses the object (skipping the # header line), checks length/positions, weight, distinctness (sort), and computes ALL 153,186,256 pairs with the full distance histogram. Object file sha256 (own computation): bcc65d37103ba87d834f6ef818435dffb9a298eccbfafd751fc37c6fd4738454 (equals INDEX.csv and the README prefix bcc65d37; file name A-40-4-5-17504words.txt).
- words parsed: 17504 (INDEX.csv value 17504); lines rejected: 0; words with weight != 5: 0; duplicate words: 0
- pairs examined: 153186256 (expected M(M-1)/2 = 153186256); minimum distance: 4
- distance histogram (distance:count): 4:1466291 6:15167159 8:60990739 10:75562067
- result: CHECK_OK (wall time 1.11 s)
The package's own checker uses neighbourhood lookup instead of all pairs for codes above 2*10^8 pairs; mine is the exhaustive all-pairs route, so it is independent of that method.

## 3. Live table
Fetched once with plain curl on 2026-12-10T08:53:05Z (UTC); HTTP 200, Last-Modified Tue, 08 Dec 2026 21:24:43 GMT, Content-Length 132066, sha256 de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973 (byte-identical to the page the package fetched at 2026-12-10T08:44:40Z: same sha256, same Last-Modified and ETag).
- Section: h3 "Bounds on A(n,4,5)", cell n = 40, page source line 851: `<td><a href="cwc/d4/a40.4.5.17495H">17495</a><sup>Di</sup></td>`
- Live lower bound 17495 (label Di); upper bound in the cell: none printed (the list is marked "Lower bounds only").
- Mirror cell A(40,4,35): not listed in the page (the longer-code lists give only the small weight; the main tables stop at n <= 28). Nothing to compare; by complement the same code gives A(40,4,35) >= 17504.
- Equals RECORD.md: cell text on that line is identical to the one quoted in RECORD.md; lower bound 17495, label Di.
- M = 17504 > 17495: margin 9.
- Upper bound handling for A(n,4,5): Johnson bound, computed by me from the page: first Johnson bound floor(n/5 * A(n-1,4,4)) with A(39,4,4) = 2223, an exact value in the page section "Values of A(n,4,3) and A(n,4,4)", gives 17784. I also ran the full chain min(first, second Johnson bound) upward from the exact cell A(23,4,5) = 1771 (main table, marked optimal) to n = 40 with the page values of A(m,4,4); the chain gives the same 17784, so the second Johnson bound does not improve it. Independent of the page, the pure recursion from A(m,4,2) = floor(m/2) through w = 3, 4 gives 17784. Package number 17784 equals my first-Johnson number; it is a valid upper bound (the first Johnson bound with an exact A(n-1,4,4) is a theorem). M = 17504 <= 17784. The page prints no upper bound for this list, so C8 is not applicable in its literal form ("tabulated upper bound" does not exist); the package states this explicitly (README "Not claimed", Compared to table labelled Johnson, RECORD.md, PREREG). I accept the Johnson bound as the substitute, and M is below it by 280.

## 4. arXiv values
arXiv:2608.13906 (Echols): abstract page read (124 improved cells, no per-cell values in the abstract); the full HTML text was also read, and its Table 1 (as printed in the HTML text; I did not count the rows) has no row for A(40,4,5). arXiv:2607.19550 (Lysenstoen): abstract read; it names only A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8), none of which is this cell; the full text was not extracted (could not check the paper body). arXiv:2611.24958 (thirteen codes, d=4 w=5 etc.): abstract and full HTML text read; its Table 1 lists n = 16, 20, 25, 29, 29, 36, 38, 39, 44, 54, 55, 60, 62 and no row for this cell. Another arXiv search (export API, constant-weight, sorted by date, up to 2026-12-08) found no further constant weight code paper with values for this cell (the only related hit, 2612.10234, is asymptotic). The search is not exhaustive (could not check beyond that).

## 5. Statements in the package
- README "## What": claims (a) 17504 distinct words, length 40, weight 5, min distance 4; (b) exceeds the lower bound 17495; (c) does not exceed the Johnson bound 17784, "of the cell as recorded in RECORD.md from the table fetched at 2026-12-10T08:44:40Z"; (d) mirror by complement is stated as "at least", not as a table fact. All of (a)-(d) match my checks and my own table read. It does not say that the table lists an upper bound; the later parts say it does not. The scope is exactly as strong as the evidence: no claim about arXiv papers is made in the What sentence.
- Margin 9 and M 17504, sha256 prefix bcc65d37: correct. Label Di: correct. "Compared to" row: lower bound 17495, upper 17784 (Johnson), Last-Modified, fetch time: correct. "Not claimed" list: no overstatement (not optimal; only this cell and its complement; not a new method; not byte-for-byte reproducible; not yet in the table).
- DEFECT (minor): README "Not claimed" says "only a code larger than the best value we found, 17500", but the table value (and the start code size) is 17495; 17500 is an intermediate size of the search. The sentence is inconsistent with the same README's "Compared to" table and with the other eight packages. It understates rather than overstates the claim, but should be corrected to 17495.
- Count of words shared with the start code (README): I fetched the start code from the table link in RECORD.md and recomputed the overlap: the object shares 17064 of its 17504 words with the 17495-word start code; the README states 17064: matches.
- Checker description (README/RUN_IT_YOURSELF): says that above 2*10^8 pairs it uses distance-neighbourhood lookup plus a second shared-subset route rather than all pairs; honest. Not rerun by me; my own all-pairs check agrees with its verdict.
- INDEX.csv: cell A(40;4;5), value 17504 (= word count), table_value 17495 (= live lower bound), fetched 2026-12-10T08:44:40Z, file name and sha256 match the object.
- SHA256SUMS integrity: at the time of my check (verdict time) 16 of 18 lines verify; mismatch for the-record-we-beat/RECORD.md, verify-it-yourself/run_checks.sh (the files were changed after the sums were written; object and README hash lines are fine). This does not affect any criterion clause, but the packager should regenerate SHA256SUMS.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | 0/1 words, one per line; 17504 lines |
| C2 distinct | yes | own checker: duplicates 0 |
| C3 length 40 | yes | own checker: 0 rejected lines, all positions < 40 / all lines 40 characters |
| C4 weight 5 | yes | own checker: wrong-weight 0 |
| C5 distance >= 4, d even | yes | all 153186256 pairs, minimum distance 4; d = 4 is even |
| C6 M > live lower bound and mirror | yes | 17504 > 17495 (margin 9) live cell Di; mirror A(40,4,35) not listed |
| C7 M > arXiv values | yes | no value for this cell in 2608.13906 Table 1 / 2611.24958 Table 1; 2607.19550 abstract names other cells (paper body not read) |
| C8 M <= upper bound | yes (n/a as tabulated) | 17504 <= 17784 Johnson, derived by me; no tabulated bound exists in this list |

pass: true
