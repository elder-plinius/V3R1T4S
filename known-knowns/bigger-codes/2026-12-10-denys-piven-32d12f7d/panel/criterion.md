# CRITERION verdict: constant-weight-codes, cell A(55,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim packages, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T08:58:14Z

## 1. Criterion clauses
Bank success criterion (verbatim): "Success means an explicit list of M distinct binary vectors of length n, each with Hamming weight exactly w, with all pairwise distances >= d (d even), where M is STRICTLY GREATER (direction: max) than the lower bound shown at verification time in the (n,d,w) cell of https://aeb.win.tue.nl/codes/Andw.html (also checking the mirror cell A(n,d,n-w)), and also strictly greater than any value for that cell in arXiv:2608.13906 (Echols, 124 improved cells), arXiv:2607.19550 (Lysenstoen) or any newer arXiv paper. M must not exceed the tabulated upper bound; exceeding it means a bug."

Split for this cell (n=55, d=4, w=5):
- C1 explicit list of binary vectors: the object is a plain-text file of 66598 lines after one # header line; format here: positions format (n = 55, w = 5, 5 characters per line; the file header line states the encoding). It is a lossless, deterministic plain-text encoding of the binary vectors; I decoded every line with the stated alphabet and my C checker rebuilt the 64-bit words from it (0 badlines: each position valid, strictly increasing, < n). I judge C1 met: it is an explicit list of M binary vectors (each vector is given by its support), not a generator or a certificate; reproducing the 0/1 form takes one trivial map and the format is chosen because of the 1 MB limit (0/1 form would be about 3.7 MB).
- C2 distinct.
- C3 length n = 55.
- C4 weight exactly w = 5.
- C5 all pairwise distances >= d = 4; d is even.
- C6 M > live lower bound of the cell A(55,4,5) and of the mirror A(55,4,50).
- C7 M > any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or newer arXiv papers.
- C8 M <= tabulated upper bound.

## 2. Own checker output
Own checker written from scratch in C (uint64_t words, __builtin_popcountll, cc -O3, run under taskpolicy -b); parses the object (skipping the # header line), checks length/positions, weight, distinctness (sort), and computes ALL 2,217,613,503 pairs with the full distance histogram. Object file sha256 (own computation): 32d12f7d3eee7b0aa3aeb4082ae2ac7e6f1e654527897ddb7cc183b82dd26be0 (equals INDEX.csv and the README prefix 32d12f7d; file name A-55-4-5-66598words.txt).
- words parsed: 66598 (INDEX.csv value 66598); lines rejected: 0; words with weight != 5: 0; duplicate words: 0
- pairs examined: 2217613503 (expected M(M-1)/2 = 2217613503); minimum distance: 4
- distance histogram (distance:count): 4:8124082 6:124633901 8:734222840 10:1350632680
- result: CHECK_OK (wall time 18.16 s)
The package's own checker uses neighbourhood lookup instead of all pairs for codes above 2*10^8 pairs; mine is the exhaustive all-pairs route, so it is independent of that method.

## 3. Live table
Fetched once with plain curl on 2026-12-10T08:53:05Z (UTC); HTTP 200, Last-Modified Tue, 08 Dec 2026 21:24:43 GMT, Content-Length 132066, sha256 de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973 (byte-identical to the page the package fetched at 2026-12-10T08:44:40Z: same sha256, same Last-Modified and ETag).
- Section: h3 "Bounds on A(n,4,5)", cell n = 55, page source line 880: `<td><a href="cwc/d4/a55.4.5.66596H">66596</a><sup>Sma</sup></td>`
- Live lower bound 66596 (label Sma); upper bound in the cell: none printed (the list is marked "Lower bounds only").
- Mirror cell A(55,4,50): not listed in the page (the longer-code lists give only the small weight; the main tables stop at n <= 28). Nothing to compare; by complement the same code gives A(55,4,50) >= 66598.
- Equals RECORD.md: cell text on that line is identical to the one quoted in RECORD.md; lower bound 66596, label Sma.
- M = 66598 > 66596: margin 2.
- Upper bound handling for A(n,4,5): Johnson bound, computed by me from the page: first Johnson bound floor(n/5 * A(n-1,4,4)) with A(54,4,4) = 6183, an exact value in the page section "Values of A(n,4,3) and A(n,4,4)", gives 68013. I also ran the full chain min(first, second Johnson bound) upward from the exact cell A(23,4,5) = 1771 (main table, marked optimal) to n = 55 with the page values of A(m,4,4); the chain gives the same 68013, so the second Johnson bound does not improve it. Independent of the page, the pure recursion from A(m,4,2) = floor(m/2) through w = 3, 4 gives 68156. Package number 68013 equals my first-Johnson number; it is a valid upper bound (the first Johnson bound with an exact A(n-1,4,4) is a theorem). M = 66598 <= 68013. The page prints no upper bound for this list, so C8 is not applicable in its literal form ("tabulated upper bound" does not exist); the package states this explicitly (README "Not claimed", Compared to table labelled Johnson, RECORD.md, PREREG). I accept the Johnson bound as the substitute, and M is below it by 1415.

## 4. arXiv values
arXiv:2611.24958 (read abstract and the full HTML text including its Table 1 of 13 cells): lists A(55,4,5) >= 66144 (previous 65164) and A(62,4,5) >= 107360; it also uses A(54,4,4) = 6183 and quotes the same upper bound 68013 for this cell. 66144 < 66598, so M exceeds it. arXiv:2608.13906 (Echols): abstract page read (124 improved cells, no per-cell values in the abstract); the full HTML text was also read, and its Table 1 (as printed in the HTML text; I did not count the rows) has no row for A(55,4,5). arXiv:2607.19550 (Lysenstoen): abstract read; it names only A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8), none of which is this cell; the full text was not extracted (could not check the paper body). arXiv:2611.24958 (thirteen codes, d=4 w=5 etc.): abstract and full HTML text read; its Table 1 lists n = 16, 20, 25, 29, 29, 36, 38, 39, 44, 54, 55, 60, 62 and a row for this cell (see above). Another arXiv search (export API, constant-weight, sorted by date, up to 2026-12-08) found no further constant weight code paper with values for this cell (the only related hit, 2612.10234, is asymptotic). The search is not exhaustive (could not check beyond that).

## 5. Statements in the package
- README "## What": claims (a) 66598 distinct words, length 55, weight 5, min distance 4; (b) exceeds the lower bound 66596; (c) does not exceed the Johnson bound 68013, "of the cell as recorded in RECORD.md from the table fetched at 2026-12-10T08:44:40Z"; (d) mirror by complement is stated as "at least", not as a table fact. All of (a)-(d) match my checks and my own table read. It does not say that the table lists an upper bound; the later parts say it does not. The scope is exactly as strong as the evidence: no claim about arXiv papers is made in the What sentence.
- Margin 2 and M 66598, sha256 prefix 32d12f7d: correct. Label Sma: correct. "Compared to" row: lower bound 66596, upper 68013 (Johnson), Last-Modified, fetch time: correct. "Not claimed" list: no overstatement (not optimal; only this cell and its complement; not a new method; not byte-for-byte reproducible; not yet in the table).
- Count of words shared with the start code (README): I fetched the start code from the table link in RECORD.md and recomputed the overlap: the object shares 66551 of its 66598 words with the 66596-word start code; the README states 66551: matches.
- Checker description (README/RUN_IT_YOURSELF): says that above 2*10^8 pairs it uses distance-neighbourhood lookup plus a second shared-subset route rather than all pairs; honest. Not rerun by me; my own all-pairs check agrees with its verdict.
- INDEX.csv: cell A(55;4;5), value 66598 (= word count), table_value 66596 (= live lower bound), fetched 2026-12-10T08:44:40Z, file name and sha256 match the object.
- SHA256SUMS integrity: at the time of my check (verdict time) 16 of 18 lines verify; mismatch for the-record-we-beat/RECORD.md, verify-it-yourself/run_checks.sh (the files were changed after the sums were written; object and README hash lines are fine). This does not affect any criterion clause, but the packager should regenerate SHA256SUMS.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | positions format, lossless decoding, header states the encoding; read as explicit list; 66598 lines |
| C2 distinct | yes | own checker: duplicates 0 |
| C3 length 55 | yes | own checker: 0 rejected lines, all positions < 55 / all lines 55 characters |
| C4 weight 5 | yes | own checker: wrong-weight 0 |
| C5 distance >= 4, d even | yes | all 2217613503 pairs, minimum distance 4; d = 4 is even |
| C6 M > live lower bound and mirror | yes | 66598 > 66596 (margin 2) live cell Sma; mirror A(55,4,50) not listed |
| C7 M > arXiv values | yes | 66144 (2611.24958) < 66598 |
| C8 M <= upper bound | yes (n/a as tabulated) | 66598 <= 68013 Johnson, derived by me; no tabulated bound exists in this list |

pass: true
