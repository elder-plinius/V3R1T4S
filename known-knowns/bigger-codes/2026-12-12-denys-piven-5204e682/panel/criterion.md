# CRITERION verdict: constant-weight-codes, cell A(49,6,6)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T10:59:26Z

## 1. Criterion clauses
Bank criterion split for this package (n=49, d=6, w=6, M=10138):
- C1 explicit list: the object file is an explicit list, one word per line, after one `#` description line (documented in the README).
- C2 distinct words.
- C3 every word has length n=49 (0/1 characters, character i = coordinate i).
- C4 every word has weight exactly 6.
- C5 all pairwise distances >= 6, d = 6 even.
- C6 M strictly greater than the live lower bound of the cell A(49,6,6) and of the mirror cell A(49,6,43).
- C7 M strictly greater than any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= tabulated upper bound (the page prints 13793 in the cell, so it is a tabulated value).

## 2. Own checker output
My own C program (all pairs, no sampling; uint64_t, __builtin_popcountll, cc -O3), run on the object file:
```
sha256 5204e682605e985affde046221a468768fdd2c48f928cd22a7c010cd3288ac85
n=49 d=6 w=6 words=10138 comment_lines=1 badlen/alphabet=0 wrongweight=0 duplicates=0 mindist=6
hist: 6:1036774 8:6703109 10:21311413 12:22333157
odd distances present: 0
```
- 10138 words, all of length 49 over {0,1}, all weight 6, no duplicate, minimum distance 6, no odd distance. The histogram sums to 51384453 = C(10138,2).
- The histogram is identical to the one in the package's RUN_IT_YOURSELF.md and RECEIPTS.md (I did not run the package's own Python checker; I compared its published output with mine).
- Start code: I downloaded the table's hosted code (10135 words, $BASE=16 hex, bit i = coordinate i) and recomputed the shared words with the object: 9841 shared, as claimed. The start code is itself a valid code by my checker (10135 words, weight 6, min distance 6).
- Smoke test: `hunt3` built with cc -O3 -march=native from the package's own how-we-built-it/hunt3.c, started from the hosted code written as hex words (without the $BASE line): `./hunt3 49 6 6 start.txt out.txt 30 1` (background priority, 30 s). Output: "space 13983816, 13803 neighbours per word, start 10135, after fill 10135, profile 0, cache off" and "start 10135 best 10135 iters 5056"; no out.txt written (it writes only on growth). So the program builds, runs and reads that start code; C(49,6) = 13983816 and 13803 neighbours per word agree with the weight-6 geometry. The 30 s run did not itself reproduce a gain, which COMMANDS.md says it would not.

## 3. Live table
- Fetched once with plain curl, https://aeb.win.tue.nl/codes/Andw.html, 2026-12-12T10:53:34Z, HTTP 200, Last-Modified Fri, 11 Dec 2026 12:42:13 GMT, ETag "20654-6625b0571a7a5", Content-Length 132692, sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb. Same page (same sha256, same Last-Modified) as in RECORD.md (fetched 2026-12-11T21:11:47Z).
- The cell as printed (page line 1400): `<td><a href="cwc/d6/a49.6.6.10135H">10135</a><sup>Piv</sup>-13793</td>`. Lower bound 10135 (label Piv), upper bound 13793 (printed, no label). It matches RECORD.md.
- Position: section "Values of A(n,6,6)", in the list for longer codes (header row n = 47..55, value row below), as RECORD.md says; the main d=6 table ends at n = 29.
- Mirror cell A(49,6,43): not printed on the page (the page lists w up to n/2 only), so the mirror lower bound is the same 10135 by complement; M exceeds it.
- Label Piv on the page: "Denys Piven, email 2026-12-10 with 28 codes." matches the README. Another page line names this cell: the polishing list "A(49,6,6) >= 9947 (g)", lower than 10135.

## 4. arXiv values
- arXiv:2608.13906 (Echols): abstract page and HTML full text read; Table 1 parsed completely (124 rows, the stated number). Its d=6, w=6 rows are n = 30, 34, 35 only; no row for (49,6,6) or (49,6,43). No value for this cell, so C7 holds against it.
- arXiv:2607.19550 (Lysenstoen, A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)): abstract page and HTML full text read; improved cells are those four. No value for A(49,6,6).
- Newer papers: I searched the arXiv listing API three times (queries on "constant weight codes", constant-weight + Brouwer, constant weight + lower bounds, sorted by date; the newest hit dated 2026-12-07) and read the HTML text of 2603.00174, 2610.24025, 2611.24958, 2611.03682 and 2612.10234. A regex search for (49,6,6) and (49,6,43) found nothing in any of them.
- Coverage: I could not read the PDFs (no PDF text tool); I relied on arXiv's HTML versions. The search is by keyword and cannot rule out a paper my queries did not surface. I could not check the code repositories attached to these papers.

## 5. Statements in the package
- README "## What" (the confirmed-scope sentence): 10138 distinct words of length 49, weight 6, minimum distance 6, so also A(49,6,43) >= 10138 by complement; exceeds 10135 and does not exceed 13793 as recorded in RECORD.md from the table fetched at 2026-12-11T21:11:47Z. All covered by evidence I produced (checker, table cell, same page sha256). The complement remark is a mathematical consequence, not a table claim. It is exactly as strong as the evidence and does not claim strictness against arXiv.
- Margin 3 = 10138 - 10135: correct. sha256 prefix 5204e682...: correct. INDEX.csv (cell A(49;6;6), value 10138, table_value 10135, fetched 2026-12-11T21:11:47Z, file, full sha256): all fields match the object and RECORD.md.
- Counts: "51,384,453 pairs" correct; "about 80 seconds" agrees with RECEIPTS.md (75 s); "no 4-subset of ones occurs in two words" is the right rule (t = w - d/2 = 3); the description of the checker matches check_cw.py and the three planted bugs match planted_bugs.py.
- Construction paragraph and COMMANDS.md: "22 slices, 7200 seconds, 10135 -> 10136 -> 10137 -> 10138": the log has 22 slice lines whose seconds sum to exactly 7200, with gains at the three steps stated. The gains come from slices that started from the best code held (no neighbour seed produced a gain). Shared words 9841 recomputed. "Slices of 300 seconds": the logged slices are 313-336 s each (300 s search plus overhead); minor.
- The start code is the table's code of this cell (label Piv, the claimant's own earlier code); README says so in the "Not claimed" list and Credits, and expects smaller values. The statement that it "was grown from Kerem Dilker's 10134-word code, the table's code for this cell before 2026-12-10" is consistent with the title of the earlier closed pull request for this cell (table 10134) and I did not otherwise verify it from the live page.
- Statement not true at the time of this check: the "Compared to" table says the earlier V3R1T4S pull request #1432 (10137 words) was "closed on 2026-12-12". When I looked (2026-12-12, about 10:57 UTC, via the public GitHub CLI) it was still OPEN. The claimant announced it will be closed once this package is filed, so this is a statement about a future event written in the past tense; it has to be true when the package is filed. The earlier pull request #1406 (10135) is CLOSED, not merged.
- "Not yet in Brouwer's table at the fetch above": true (live lower bound still 10135).
- RECORD.md location sentence ("list for longer codes headed \"Values of A(n,6,6)\" ... under n = 49; the main table of the d = 6 section stops at smaller n") is correct for this cell.
- The upper bound 13793 is a tabulated value (printed in the cell, no label); no Johnson-bound derivation is needed or used.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | object file, one word per line (one `#` line, documented) |
| C2 distinct | yes | own checker: 0 duplicates among 10138 |
| C3 length 49 | yes | own checker: 0 bad length or alphabet |
| C4 weight 6 | yes | own checker: 0 wrong weight |
| C5 distance >= 6, d even | yes | own checker, all 51384453 pairs: min distance 6, no odd distance |
| C6 M > live lower bound and mirror | yes | 10138 > 10135 (live cell, fetched 2026-12-12T10:53:34Z, same page as RECORD.md); mirror A(49,6,43) not printed on the page |
| C7 M > arXiv values | yes (coverage limits stated in section 4) | no value for this cell in 2608.13906 (all 124 rows), 2607.19550, or the newer papers I could read |
| C8 M <= upper bound | yes | 10138 <= 13793 (tabulated, printed in the cell) |

Criterion met. One statement ("closed on 2026-12-12" for the earlier pull request) was not yet true at my check and must be true at filing; it does not touch the object or any numeric claim.

pass: true
