# CRITERION verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package, the bank's success criterion and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T10:57:53Z

## 1. Criterion clauses
Bank criterion split for this package (n=26, d=6, w=11, M=12727):
- C1 explicit list: the object file is an explicit list, one word per line, after one `#` description line (documented in the README).
- C2 distinct words.
- C3 every word has length n=26 (0/1 characters, character i = coordinate i).
- C4 every word has weight exactly 11.
- C5 all pairwise distances >= 6, d = 6 even.
- C6 M strictly greater than the live lower bound of the cell A(26,6,11) and of the mirror cell A(26,6,15).
- C7 M strictly greater than any value for this cell in arXiv:2608.13906, arXiv:2607.19550 or any newer arXiv paper.
- C8 M <= tabulated upper bound (the page prints 42017, label Mo, so it is a tabulated value).

## 2. Own checker output
My own C program (all pairs, no sampling; uint64_t, __builtin_popcountll, cc -O3), run on the object file:
```
sha256 9bdf29dacdd50392b4c7f478d9b40cc7aee9fe6508443c263dd153700584f5a1
n=26 d=6 w=11 words=12727 comment_lines=1 badlen/alphabet=0 wrongweight=0 duplicates=0 mindist=6
hist: 6:984553 8:4579826 10:14687283 12:24430752 14:21994062 16:11135360 18:2811114 20:345286 22:13665
odd distances present: 0
```
- 12727 words, all of length 26 over {0,1}, all weight 11, no duplicate, minimum distance 6, no odd distance. The histogram sums to 80981901 = C(12727,2).
- The histogram is identical to the one in the package's RUN_IT_YOURSELF.md and RECEIPTS.md (I did not run the package's own Python checker; I compared its published output with mine).
- Start code: I downloaded the table's hosted code (12724 words, $BASE=16 hex, bit i = coordinate i) and recomputed the shared words with the object: 12448 shared, as claimed. The start code itself is a valid code (length 26, weight 11, min distance 6 by my checker).
- Smoke test: `hunt3` built with cc -O3 -march=native from the package's own how-we-built-it/hunt3.c, started from the hosted code written as hex words (without the $BASE line): `./hunt3 26 6 11 start.txt out.txt 30 1` (background priority, 30 s). Output: "space 7726160, 5940 neighbours per word, start 12724, after fill 12724, profile 0, cache off" and "start 12724 best 12724 iters 49664"; no out.txt written (it writes only on growth). So the program builds, runs and reads that start code and the numbers in COMMANDS.md (C(26,11) = 7726160, 5940 neighbours) are right; the 30 s run did not itself reproduce a gain, which COMMANDS.md says it would not.

## 3. Live table
- Fetched once with plain curl, https://aeb.win.tue.nl/codes/Andw.html, 2026-12-12T10:53:34Z, HTTP 200, Last-Modified Fri, 11 Dec 2026 12:42:13 GMT, ETag "20654-6625b0571a7a5", Content-Length 132692, sha256 17f9c7963cb0e72980c3357e61589d09456f2d328555558adfadce1c7f18a8fb. Same page (same sha256, same Last-Modified) as in RECORD.md (fetched 2026-12-11T21:11:47Z).
- The cell as printed (page line 1115): `<td><a href="cwc/d6/a26.6.11.12724H">12724</a><sup>Ali</sup>-42017<sup>Mo</sup></td>`. Lower bound 12724 (label Ali), upper bound 42017 (label Mo). It matches RECORD.md.
- Position: this cell is in the MAIN table of the section headed "Bounds on A(n,6,w)" (row n=26, column w=11; that table has rows n up to 29 and columns w = 4..14). The page marks the heading as an h1, not an h3. It is not in a list for longer codes.
- Mirror cell A(26,6,15): the page prints no such cell (a text search for it finds nothing; the tables list w up to 14), so the mirror lower bound is the same 12724 by complement; M exceeds it.
- Label texts on the page: "Ali: Masoud Alipour, email 2026-12-10 with 4 new codes." and the Mo text citing A(26,6,11) <= 42017. Both match the README's credits (except the truncation noted in section 5).
- Other places on the page that name the cell: only the "polishing" list (A(26,6,11) >= 11660, a group code, lower than 12724). No value for this cell above 12724.

## 4. arXiv values
- arXiv:2608.13906 (Echols, "New lower bounds for constant-weight codes via seeded bit-swap tabu search"): abstract page and the HTML full text read; Table 1 parsed completely (124 rows, the stated number). It has no row for (26,6,11) or (26,6,15). Its d=6 rows are for w=5 and w=6 only. No value for this cell, so C7 holds against it.
- arXiv:2607.19550 (Lysenstoen, A(23,6,10), A(24,6,10), A(23,6,11), A(24,6,8)): abstract page and HTML full text read. Its improved cells are those four (later polished values 2981, 3550, 1857, 4216 are in the live table). It mentions A(26,6,8) only as a composition below a surviving code. No value for A(26,6,11).
- Newer papers: I searched the arXiv listing API three times (queries on "constant weight codes", constant-weight + Brouwer, constant weight + lower bounds, sorted by date; the newest hit dated 2026-12-07) and read the HTML text of 2603.00174, 2610.24025 (prescribed-automorphism search, eight A(n,6,w) cells with n = 27..29), 2611.24958 (thirteen cyclic-orbit codes), 2611.03682 (kissing numbers; A(n,8,8) for n = 32..39) and 2612.10234. A regex search for the triple (26,6,11) and its mirror (26,6,15) found nothing in any of them.
- Coverage: I could not read the PDFs (no PDF text tool); I relied on arXiv's HTML versions. The search is by keyword and cannot rule out a paper my queries did not surface. I could not check the code repositories attached to these papers.

## 5. Statements in the package
- README "## What" (the confirmed-scope sentence): says 12727 distinct words of length 26, weight 11, minimum distance 6, so also A(26,6,15) >= 12727 by complement; exceeds 12724 and does not exceed 42017 as recorded in RECORD.md from the table fetched at 2026-12-11T21:11:47Z. Every part is covered by evidence I produced (checker, table cell, same page sha256). The complement remark is a mathematical consequence, not a table claim. It is exactly as strong as the evidence. It rests on the table of 2026-12-11 and does not claim strictness against arXiv.
- Margin 3 = 12727 - 12724: correct. sha256 prefix 9bdf29da...: correct. INDEX.csv (cell A(26;6;11), value 12727, table_value 12724, fetched 2026-12-11T21:11:47Z, file path, full sha256): all fields match the object and RECORD.md.
- "Compared to" table: Brouwer's table row (Last-Modified, 12724 / 42017, fetch time) is correct. The second row lists the claimant's site with 12727 "this same code": the site's record list (data/records.json) has A(26,6,11) = 12727 with a code file, and I checked that file word for word against the object: identical word sets. (The front page itself does not show the number.)
- Counts: "80,981,901 pairs" is correct; "about 110 seconds" agrees with RECEIPTS.md (108 s); the three planted bugs are the ones listed in planted_bugs.py. The description of what the checker does matches check_cw.py (alphabet, length, weight, distinctness, all pairs with histogram, second route by shared 9-subsets of ones, bounds comparison). The 9-subset rule (t = w - d/2 = 8) is correct.
- Construction paragraph and COMMANDS.md: slices 12724 -> 12726 -> 12727, 12 slices, 3698 seconds in total: the log has 12 lines whose seconds sum to 3698. The gains came from "seed best" slices, i.e. from the table's code, consistent with "started from the table's record code"; shared words 12448 recomputed. "No symmetry group is claimed", "Not reproducible byte for byte": consistent with the log and the wall-clock stop.
- Defect 1 (README, Credits): the Mo line is cut off mid-number: "...show A(19,6,7) <= 519, A(22,6,11) <= 50" with no end. The page text says A(22,6,11) <= 5033, A(26,6,11) <= 42017. As written the line states a wrong bound for A(22,6,11) and never reaches the A(26,6,11) bound it is cited for. Cosmetic for the claim, but a visible error in the package.
- Defect 2 (RECORD.md): "The cell is in the list for longer codes headed \"Bounds on A(n,6,w)\" (a table whose rows alternate between lengths n and values), under n = 26; the main table of the d = 6 section stops at smaller n for this weight." This is wrong: the cell is in the main table of that section (row n=26, column w=11, a table with rows up to n=29). The extracted cell text, line number and values in RECORD.md are right; only the location sentence is wrong.
- "Not yet in Brouwer's table at the fetch above": true (live lower bound still 12724).
- The upper bound 42017 is a tabulated value (label Mo); no Johnson-bound derivation is needed or used.

## Clause-by-clause result
| clause | met? | evidence |
|---|---|---|
| C1 explicit list | yes | object file, one word per line (one `#` line, documented) |
| C2 distinct | yes | own checker: 0 duplicates among 12727 |
| C3 length 26 | yes | own checker: 0 bad length or alphabet |
| C4 weight 11 | yes | own checker: 0 wrong weight |
| C5 distance >= 6, d even | yes | own checker, all 80981901 pairs: min distance 6, no odd distance |
| C6 M > live lower bound and mirror | yes | 12727 > 12724 (live cell, fetched 2026-12-12T10:53:34Z, same page as RECORD.md); mirror A(26,6,15) not printed on the page |
| C7 M > arXiv values | yes (coverage limits stated in section 4) | no value for this cell in 2608.13906 (all 124 rows), 2607.19550, or the newer papers I could read |
| C8 M <= upper bound | yes | 12727 <= 42017 (tabulated, label Mo) |

Criterion met. Two textual defects (truncated Mo credit line in README, wrong location sentence in RECORD.md) do not touch the object or any numeric claim.

pass: true
