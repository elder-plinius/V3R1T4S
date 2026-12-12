# CRITERION verdict: constant-weight-codes, cell A(41,4,5)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T11:03:39Z

## 1. Criterion clauses
Bank criterion split for this package (n=41, d=4, w=5, M=19583):
- C1 explicit list: the object file is an explicit list, one word per line, after one `#` description line (documented in the README).
- C2 distinct words.
- C3 every word has length n=41 (0/1 characters, character i = coordinate i).
- C4 every word has weight exactly 5.
- C5 all pairwise distances >= 4, d = 4 even.
- C6 M strictly greater than the live lower bound of the cell A(41,4,5) and of the mirror cell A(41,4,36).
- C7 M strictly greater than any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= tabulated upper bound. This list of the page prints lower bounds only ("Lower bounds only." under the heading), so there is no tabulated upper bound; the package uses the Johnson bound 20254 and derives it in RECORD.md. It is not a tabulated value; I re-derived it myself (below).

## 2. Own checker output
My own C program (all pairs, no sampling; uint64_t, __builtin_popcountll, cc -O3), run on the object file:
```
sha256 6868484dec9699d15110d60714390636e3d7d5d1ad04ffa1c4f4f1f07aa29006
n=41 d=4 w=5 words=19583 comment_lines=1 badlen/alphabet=0 wrongweight=0 duplicates=0 mindist=4
hist: 4:1706169 6:18194753 8:75418428 10:96417803
odd distances present: 0
```
- 19583 words, all of length 41 over {0,1}, all weight 5, no duplicate, minimum distance 4, no odd distance. The histogram sums to 191737153 = C(19583,2).
- The histogram is identical to the one in the package's RUN_IT_YOURSELF.md and RECEIPTS.md (I did not run the package's own Python checker; I compared its published output with mine).
- Start code: I downloaded the claimant's A(40,4,5) file from the raw.githubusercontent.com link (17513 hex words, no $BASE line; bit i = coordinate i), read as words of length 41 with coordinate 40 zero. It is a valid code by my checker (17513 words, weight 5, min distance 4). Shared words with the object: 17030, as claimed.
- Table code of A(39,4,5) (hosted a39.4.5.15618H, 15618 words, label Ad): read with coordinates 39 and 40 zero, 15258 of its words are in the object, as claimed. (The 17513-word start code itself contains 15348 of the Ad words.)
- Lineage check on the earlier line of codes: the README and COMMANDS.md say the log also holds an earlier line (starting from the table's 17504-word A(40,4,5) code, reaching 19570, V3R1T4S pull request #1434 for this cell) that the object does not descend from. I downloaded that earlier public 19570-word object (valid by my checker, min distance 4): it shares 12585 words with the 19583-word object (64 %), while the object shares 17030 of 17513 words (97 %) with the 17513-word start code. A code that gained 13 words by small slices from the 19570 code would be expected to keep almost all of its words; 64 % overlap fits the stated descent from the 17513-word code and not from the 19570 code.
- Log: 25 slice lines, seconds sum to 7533, as COMMANDS.md says. First lines (2026-12-10 20:51 on) are the earlier line (18860 -> 19568, ... 19569 -> 19570). The line "12-11 11:16:38 ... 19570 -> 19571 gain +1 seed ext0 reached 19571" is the slice the package describes; later "seed best" slices give 19576, 19579, 19581, 19582, 19583, i.e. sizes 17513 -> 19571 -> 19576 -> 19579 -> 19581 -> 19582 -> 19583 as README says. Reading smart_hunt.py: a derived "ext0" seed file is rebuilt when the neighbouring cell A(40,4,5) records a better code, so that slice starting from the 17513-word code is consistent with the scheduler; I could not check from the files which exact seed file each logged ext0 slice used (the log gives the tag and the size reached only).
- Smoke test: `hunt3` built with cc -O3 -march=native from the package's own how-we-built-it/hunt3.c, started from those 17513 hex words as start.txt: `./hunt3 41 4 5 start.txt out.txt 30 1` (background priority, 30 s). Output ends "start 17513 best 19567 iters 466752" (reaching 19566 after 19 s). The out.txt it wrote has 19567 words and is a valid code by my checker (min distance 4). So the program builds, runs, and from the 17513-word start fills to about 19567 in 30 s, which makes the stated 19571 in one 300 s slice plausible. It does not reproduce 19583, which COMMANDS.md says it would not.

## 3. Live table
- Fetched once with plain curl, https://aeb.win.tue.nl/codes/Andw.html, 2026-12-12T10:53:34Z, HTTP 200, Last-Modified Fri, 11 Dec 2026 12:42:13 GMT, ETag "20654-6625b0571a7a5", Content-Length 132692, sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb. Same page (same sha256, same Last-Modified) as in RECORD.md (fetched 2026-12-11T21:11:47Z).
- The cell as printed (page line 875, the first value cell of the row for n = 41..52; RECORD.md also says line 875): `<td>19258<sup>p</sup></td>`. Lower bound 19258 (label p, no hosted code, no link), no upper bound printed. Position: section "Bounds on A(n,4,5)", the list for longer codes (header row n = 41..52, value row below), marked "Lower bounds only."
- Neighbouring cells: n = 39: 15618 Ad (hosted a39.4.5.15618H); n = 40: 17504 Piv (hosted a40.4.5.17504H). The 17513-word code is not in the table.
- Mirror cell A(41,4,36): not printed on the page; the mirror lower bound is the same 19258 by complement; M exceeds it.
- Label p on the page: "using partitions" (a construction); no author named. Labels Ad and Piv: "Peter Adel, email 2026-11-09 with 13 new codes" and "Denys Piven, email 2026-12-10 with 28 codes", as in the README.
- Upper bound by my own derivation (first Johnson bound recursion A(n,4,w) <= floor(n/w * A(n-1,4,w-1)), A(38,4,2) = 19 since distance 4 on weight 2 forces disjoint supports): A(39,4,3) <= floor(39*19/3) = 247; A(40,4,4) <= floor(40*247/4) = 2470; A(41,4,5) <= floor(41*2470/5) = 20254. These are exactly the numbers in RECORD.md. It is a valid upper bound, not a tabulated value; M = 19583 is below it.

## 4. arXiv values
- arXiv:2608.13906 (Echols): abstract page and HTML full text read; Table 1 parsed completely (124 rows, the stated number). No row has d = 4. No value for (41,4,5) or (41,4,36), so C7 holds against it.
- arXiv:2607.19550 (Lysenstoen, A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)): abstract page and HTML full text read; no d=4 cell. No value for A(41,4,5).
- Newer papers: I searched the arXiv listing API three times (queries on "constant weight codes", constant-weight + Brouwer, constant weight + lower bounds, sorted by date; the newest hit dated 2026-12-07) and read the HTML text of 2603.00174, 2610.24025, 2611.24958 (thirteen codes including A(55,4,5) and A(62,4,5), not n = 41), 2611.03682 and 2612.10234. A regex search for (41,4,5) and (41,4,36) found nothing in any of them.
- Coverage: I could not read the PDFs (no PDF text tool); I relied on arXiv's HTML versions. The search is by keyword and cannot rule out a paper my queries did not surface. I could not check the code repositories attached to these papers.

## 5. Statements in the package
- README "## What" (the confirmed-scope sentence): 19583 distinct words of length 41, weight 5, min distance 4, so also A(41,4,36) >= 19583 by complement; exceeds 19258 and "does not exceed the Johnson bound 20254 of the A(41,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-11T21:11:47Z". The object, the 19258 and the derivation of 20254 are confirmed. One wording point: "as recorded in RECORD.md from the table fetched" can be read as if the table printed 20254; the table prints no upper bound here (the "Compared to" row marked "(Johnson)" and "Not claimed" say so correctly). Otherwise exactly as strong as the evidence; no strictness against arXiv is claimed.
- Margin 325 = 19583 - 19258: correct. sha256 prefix 6868484d...: correct. INDEX.csv (cell A(41;4;5), value 19583, table_value 19258, fetched 2026-12-11T21:11:47Z, file, full sha256): all fields match the object and RECORD.md.
- Construction paragraph: the start code is "our own A(40,4,5) code of 17513 words (V3R1T4S pull request #1433, not yet in the table)": correct (the table holds 17504, label Piv; pull request #1433 is open); "17030 of those 17513 words are in the object" and "15258 of the Ad words ... are in the object": recomputed. "The table has no code for A(41,4,5): its lower bound 19258 has label p": correct. The Credits line "the table's A(40,4,5) code of 17504 words, our own earlier code (pull request #1405)": correct (page shows 17504 Piv; #1405 is the closed earlier request for 17504).
- Counts: "191,737,153 pairs" correct; "about 220 seconds" agrees with RECEIPTS.md (220 s); "no 4-subset of ones occurs in two words" is the right rule (t = w - d/2 = 3) and 97915 subsets = 19583 * C(5,4); the description of the checker matches check_cw.py and the three planted bugs match planted_bugs.py. "25 slices, 7533 seconds": recomputed from the log.
- Defect (RECORD.md, last paragraph): "The hosted code this package starts from is the table's record code of the neighbouring cell A(40,4,5), 17513 words (label Ad): https://raw.githubusercontent.com/..." This is wrong on two points: the table's record code for A(40,4,5) is the 17504-word code (label Piv), not 17513 words, and label Ad belongs to the A(39,4,5) cell. The 17513-word file is the claimant's own unmerged code, as the README correctly says. RECORD.md contradicts the README here.
- Defect (RUN_IT_YOURSELF.md): "To compare with the start code: https://raw.githubusercontent.com/... (word format there: a line `$BASE=16`, then one hex word per line...)". The file at that link has no $BASE line (I counted zero lines starting with $; the first line is a hex word). README and COMMANDS.md describe it as hex words without mentioning such a line. A reader who strips a supposed first line would drop a word.
- Statement not true at the time of this check: the "Compared to" table says the earlier V3R1T4S pull request #1434 (19570 words) was "closed on 2026-12-12". When I looked (2026-12-12, about 11:02 UTC, via the public GitHub CLI) it was still OPEN. The claimant announced it will be closed once this package is filed, so this is a statement about a future event written in the past tense; it has to be true when the package is filed. The earlier pull requests #1417 and #1405 are CLOSED (not merged), as the task says.
- "Not yet in Brouwer's table at the fetch above": true (live lower bound still 19258).
- RECORD.md location sentence ("list for longer codes headed \"Bounds on A(n,4,5)\" ... under n = 41; main table of the d = 4 section stops at smaller n") is correct for this cell.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | object file, one word per line (one `#` line, documented) |
| C2 distinct | yes | own checker: 0 duplicates among 19583 |
| C3 length 41 | yes | own checker: 0 bad length or alphabet |
| C4 weight 5 | yes | own checker: 0 wrong weight |
| C5 distance >= 4, d even | yes | own checker, all 191737153 pairs: min distance 4, no odd distance |
| C6 M > live lower bound and mirror | yes | 19583 > 19258 (live cell, fetched 2026-12-12T10:53:34Z, same page as RECORD.md); mirror A(41,4,36) not printed on the page |
| C7 M > arXiv values | yes (coverage limits stated in section 4) | no d=4 value in 2608.13906 (all 124 rows), none in 2607.19550 or the newer papers I could read |
| C8 M <= upper bound | yes, against a derived (not tabulated) bound | the list prints no upper bound; Johnson bound 20254 re-derived by me; 19583 <= 20254 |

Criterion met. Two textual defects (RECORD.md misdescribes the start file as the table's A(40,4,5) code with label Ad; RUN_IT_YOURSELF.md says the start file has a $BASE line), one statement not yet true (earlier pull request "closed on 2026-12-12"), and the note that 20254 is derived, not printed. None touches the object or any numeric claim.

pass: true
