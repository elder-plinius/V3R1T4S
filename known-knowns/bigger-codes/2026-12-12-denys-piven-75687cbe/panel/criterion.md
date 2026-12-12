# CRITERION verdict: constant-weight-codes, cell A(38,6,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T11:05:10Z

## 1. Criterion clauses
Bank criterion split for this package (n=38, d=6, w=5, M=736):
- C1 explicit list: the object file is an explicit list, one word per line, after one `#` description line (documented in the README).
- C2 distinct words.
- C3 every word has length n=38 (0/1 characters, character i = coordinate i).
- C4 every word has weight exactly 5.
- C5 all pairwise distances >= 6, d = 6 even.
- C6 M strictly greater than the live lower bound of the cell A(38,6,5) and of the mirror cell A(38,6,33).
- C7 M strictly greater than any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= tabulated upper bound (the page prints 842 in the cell, so it is a tabulated value).

## 2. Own checker output
My own C program (all pairs, no sampling; uint64_t, __builtin_popcountll, cc -O3), run on the object file:
```
sha256 75687cbe0742ca9504dfee174f12466d989526239f9fcde829d5c6536ae2f3fd
n=38 d=6 w=5 words=736 comment_lines=1 badlen/alphabet=0 wrongweight=0 duplicates=0 mindist=6
hist: 6:35486 8:106396 10:128598
odd distances present: 0
```
- 736 words, all of length 38 over {0,1}, all weight 5, no duplicate, minimum distance 6, no odd distance. The histogram sums to 270480 = C(736,2).
- The histogram is identical to the one in the package's RUN_IT_YOURSELF.md and RECEIPTS.md (I did not run the package's own Python checker; I compared its published output with mine).
- Start code: I downloaded the table's hosted A(37,6,5) code (676 hex words after a $BASE=16 line, bit i = coordinate i), read as words of length 38 with coordinate 37 zero. It is a valid code by my checker (676 words, weight 5, min distance 6). Shared words with the object: 592, as claimed.
- Smoke test: `hunt3` built with cc -O3 -march=native from the package's own how-we-built-it/hunt3.c, started from those 676 hex words (without the $BASE line): `./hunt3 38 6 5 start.txt out.txt 30 1` (background priority, 30 s). Output lines: "it 8343 best 732 (12 s)", "it 14989 best 733 (20 s)", "it 15371 best 734 (20 s)", "start 676 best 734 iters 25728". The out.txt it wrote has 734 words and is a valid code by my checker (min distance 6). So the program builds, runs, and from the 676-word start fills to 734 in 30 s, which makes the stated 735 in one 300 s slice plausible. It does not reproduce 736, which COMMANDS.md says it would not.
- Log: 14 slice lines, seconds sum to 4824, as COMMANDS.md says. The line "12-11 11:42:58 ... 714 -> 735 gain +21 seed ext0 reached 735" is the slice the package describes (the 714 before the arrow is the table's bound, not a code held, as COMMANDS.md says); then "seed best" gives 736. Sizes 676 -> 735 -> 736 as README says. The log gives the seed tag and the size reached only, so I could not check from the files which exact seed file the ext0 slice used; the 592 shared words (88 % of the table's 676) and the 30 s smoke test are consistent with the description.

## 3. Live table
- Fetched once with plain curl, https://aeb.win.tue.nl/codes/Andw.html, 2026-12-12T10:53:34Z, HTTP 200, Last-Modified Fri, 11 Dec 2026 12:42:13 GMT, ETag "20654-6625b0571a7a5", Content-Length 132692, sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb. Same page (same sha256, same Last-Modified) as in RECORD.md (fetched 2026-12-11T21:11:47Z).
- The cell as printed (page line 1294): `<td>714<sup>s</sup>-842</td>`. Lower bound 714 (label s, no hosted code, no link), upper bound 842 (printed, no label). It matches RECORD.md. Position: section "Values of A(n,6,5)", the list for longer codes (header row n = 38..46, value row below); the main d=6 table ends at n = 29.
- Neighbouring cell n = 37: `676<sup>Di</sup>-732` with hosted code a37.6.5.676H, as the package says.
- Mirror cell A(38,6,33): not printed on the page; the mirror lower bound is the same 714 by complement; M exceeds it.
- Label texts on the page: "s: shortened code (from code of length n+1 and weight w or w+1)." (plus the sb and sd variants, which RECORD.md also quotes though this cell carries plain s) and "Di: Kerem Dilker, email 2026-11-26 with 31 new bounds." Both match the README credits.

## 4. arXiv values
- arXiv:2608.13906 (Echols): abstract page and HTML full text read; Table 1 parsed completely (124 rows, the stated number). Its (6,5) rows are n = 21, 43, 44, 54, 55, 56, 58, 59; no row for (38,6,5) or (38,6,33). No value for this cell, so C7 holds against it.
- arXiv:2607.19550 (Lysenstoen, A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)): abstract page and HTML full text read; no w=5 cell. No value for A(38,6,5).
- Newer papers: I searched the arXiv listing API three times (queries on "constant weight codes", constant-weight + Brouwer, constant weight + lower bounds, sorted by date; the newest hit dated 2026-12-07) and read the HTML text of 2603.00174, 2610.24025, 2611.24958 (includes A(29,6,5), not n = 38), 2611.03682 and 2612.10234. A regex search for (38,6,5) and (38,6,33) found nothing in any of them.
- Coverage: I could not read the PDFs (no PDF text tool); I relied on arXiv's HTML versions. The search is by keyword and cannot rule out a paper my queries did not surface. I could not check the code repositories attached to these papers.

## 5. Statements in the package
- README "## What" (the confirmed-scope sentence): 736 distinct words of length 38, weight 5, min distance 6, so also A(38,6,33) >= 736 by complement; exceeds 714 and does not exceed 842 as recorded in RECORD.md from the table fetched at 2026-12-11T21:11:47Z. Every part is covered by evidence I produced (checker, table cell, same page sha256). It is exactly as strong as the evidence and does not claim strictness against arXiv.
- Margin 22 = 736 - 714: correct. sha256 prefix 75687cbe...: correct. INDEX.csv (cell A(38;6;5), value 736, table_value 714, fetched 2026-12-11T21:11:47Z, file, full sha256): all fields match the object and RECORD.md.
- Construction paragraph: "the table's A(37,6,5) code (676 words, label Di, Kerem Dilker) with a zero coordinate appended was the start code"; "sizes 676 -> 735 -> 736"; "592 of the 676 start words are in the object": all recomputed or matched with the log (the lineage tag is "seed ext0", which the log legend defines as the code of A(n-1,d,w) with a zero coordinate appended). "The table has no code for A(38,6,5) (its bound 714 has label s)": correct. The Credits line for Di ("the A(37,6,5) code of 676 words with a zero coordinate appended; 592 of its words are in the object"): correct. Not overstated.
- Counts: "270,480 pairs" correct; "a few seconds" agrees with RECEIPTS.md (1 s); "no 3-subset of ones occurs in two words" is the right rule (t = w - d/2 = 2) and 7360 subsets = 736 * C(5,3); the description of the checker matches check_cw.py and the three planted bugs match planted_bugs.py. "14 slices, 4824 seconds": recomputed from the log (one slice lasted 910 s). "Slices of 300 seconds": the other logged slices are 301-302 s.
- "Not yet in Brouwer's table at the fetch above": true (live lower bound still 714).
- RECORD.md location sentence (list for longer codes headed "Values of A(n,6,5)", n = 38; main d=6 table stops at smaller n) is correct for this cell. RECORD.md and COMMANDS.md say the hosted code used is the table's record code of the neighbouring cell A(37,6,5) (label Di): correct.
- No defect found in the package texts for this cell.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | object file, one word per line (one `#` line, documented) |
| C2 distinct | yes | own checker: 0 duplicates among 736 |
| C3 length 38 | yes | own checker: 0 bad length or alphabet |
| C4 weight 5 | yes | own checker: 0 wrong weight |
| C5 distance >= 6, d even | yes | own checker, all 270480 pairs: min distance 6, no odd distance |
| C6 M > live lower bound and mirror | yes | 736 > 714 (live cell, fetched 2026-12-12T10:53:34Z, same page as RECORD.md); mirror A(38,6,33) not printed on the page |
| C7 M > arXiv values | yes (coverage limits stated in section 4) | no value for this cell in 2608.13906 (all 124 rows), 2607.19550, or the newer papers I could read |
| C8 M <= upper bound | yes | 736 <= 842 (tabulated, printed in the cell) |

Criterion met. No defect found in the package statements.

pass: true
