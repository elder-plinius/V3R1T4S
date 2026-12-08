# CRITERION verdict: brouwer-mixed-binary-ternary-codes, cell N(2,12,7)
context: fresh reviewer (new subagent context started for the CRITERION role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T20:05:17Z

## 1. Bank entry

Fetched once at 2026-12-08T19:35:59Z: `https://raw.githubusercontent.com/elder-plinius/V3R1T4S/main/bank/targets.json`, HTTP 200, sha256 `7c3942f228807b3bd1eae1b636f557aca64344161137e8bda5566081a6b846a2` (6427050 bytes). One entry with id `brouwer-mixed-binary-ternary-codes`. A program compared both fields with the text quoted in the brief, as Python string equality:

```
entries with id: 1
success_criterion equal: True
verification_method equal: True
```

## 2. My own all-pairs check

I wrote and ran this before reading verify-it-yourself/. It is a standard-library Python script (Python 3.15.2, run with `-I`) in my scratch folder. It skips the `#` line, checks each word's length (14), checks that the first 2 places are in {0,1} and the last 12 in {0,1,2}, checks distinctness, and computes the Hamming distance of every pair with no sampling.

```
sha256 001d1b50dafb9733d7a34e4ce1bea2a7c2d4019b0a20b0908171b947fff9c249
comment lines 1
M 171 alphabet/length violations 0 distinct 171
pairs 14535 min distance 7 distribution [(7, 3600), (8, 3681), (9, 396), (10, 3582), (11, 2745), (12, 126), (13, 405)]
```

M = 171, minimum distance 7, the sha256 matches the claim, and the distance distribution matches the claimant's. After that I read the claimant's checker and ran `sh verify-it-yourself/run_checks.sh` on a copy of the package. It printed `PASS`, and its output is byte-identical to the expected output in RUN_IT_YOURSELF.md and to the first block of verify-it-yourself/RECEIPTS.md.

## 3. Live table and literature

Fetched once at 2026-12-08T19:36:13Z with plain curl: `https://aeb.win.tue.nl/codes/23codes.html`, HTTP 200, sha256 `846761159fcca6e798ad80433cdccf757497382644f0513c2a53f4538e6af8e7`, Last-Modified `Tue, 08 Dec 2026 13:14:42 GMT`, ETag `"cb61-6621f2015b144"`, Content-Length 52065. The sha256, Last-Modified, ETag and length are the same as in the-record-we-beat/RECORD.md, so the page has not changed since the claimant's fetch at 18:16:25Z.

Section `d = 7` has a single table. Its header row is `m\n, 0, 1, ..., 14`; parsed, n = 12 is column index 13. Row m = 2 is `2, 1, 1, 1, 1, 1, 2, 3, 4, 9, 19-24, 36-56, 77-144, 162-432`, so the cell N(2,12,7) reads `<td>162-432</td>`: lower bound 162, upper bound 432. 162 < 171 ≤ 432, and m = 2 ≥ 1, n = 12 ≥ 1. The page's notes for this cell are "The bounds N(1,12,7) ≥ 108 and N(2,12,7) ≥ 162 and N(3,11,7) ≥ 108 follow from N(0,13,7) ≥ 162." and "The bound N(0,13,7) ≥ 162 follows by explicit construction (18 cosets of <1011100011122,0100011122111>) due to spaik, 2011-06-11." No other note on the page names N(2,12,7).

Literature: one arXiv search at 2026-12-08T19:36:40Z (`all: mixed binary ternary codes`, newest first), HTTP 200, 10 results. The only coding-theory hit is 1606.06930, "Semidefinite bounds for mixed binary/ternary codes", which is about upper bounds. No result gives a lower bound for N(2,12,7) at or above 171. The package does not describe a literature search of its own, so on the day the criterion's "not already exceeded" condition rests on this search. It was arXiv only; I did not search journals separately.

## 4. Package statements

Scope sentence (README "## What", first paragraph): 171 distinct words, 2 binary then 12 ternary places, minimum distance 7, above 162 and not above 432 of the cell as recorded from the 18:16:25Z fetch. Every part holds (sections 2 and 3). It claims no more than that.

Credits: A. E. Brouwer is credited as the table's author, with the URL and the 1998 paper. The present lower bound 162 is credited to spaik, 2011-06-11, with both page notes quoted. The quotes match the page text, apart from the anchor markup and line breaks, and the forum link the page gives is included. No forbidden wording: a case-insensitive grep for solved, first ever, breakthrough, world record and record-breaking found nothing.

(a) No copy of someone else's code. Step A is the package's own seeded search. I rebuilt it: it is a union of 18 cosets of C2 (my check: `cosets 18 union==A True`). README states plainly that it was not checked whether these are spaik's 18 cosets.

(b) Run times. README, RUN_IT_YOURSELF.md and COMMANDS.md all state 1263.8 CPU seconds, which is the figure in how-we-built-it/logs/rebuild-run.log. COMMANDS.md says the original logs record no run times, which is true: those logs have no time lines.

(c) Counts and settings. I ran how-we-built-it/rebuild.sh on a Linux x86-64 machine (Debian 13, gcc 14.2.0, Python 3.13.5, numpy 2.5.5, networkx 3.7). My copy differed in one way only: the temporary folder was fixed and the cleanup trap removed, so the intermediate codes were kept. It printed `PASS`. Its output equals logs/rebuild-run.log except for the CPU-time line: mine was 1604.6 on a shared, loaded machine against 1263.8 in the log. That is load-dependent and not a discrepancy of substance. Every line after the first of each original log (steps A, D, E, F) appears unchanged in my output. Reproduced from the logs: target reached at step 3722 (A), at step 6141 with 165 words (D), and step F best 171 first at step 6, in 20000 steps with target 432. The step A and D seed is 1 and their targets are 162 and 163. The intermediate sha256 values match. My own checks on the kept intermediates and on the object (numpy on the Linux machine; standard library locally):

```
C2 size 9 nonzero weights [9, 12]
1111111100200 in C2 True place8 0 ; with place 8 removed 111111110200
A 162 distinct 162 mind 7 cosets 18 union==A True
B 162 mind 7 alph ok True ; B closed/orbits (True, 54)
D 165 mind 7 closed/orbits (True, 55) common with B 0
E 168 mind 7 E contains D True added 3
F 171 mind 7 F&E 165 F&B 0 F==object True closed/orbits (True, 57)
space 2125764 ; free points vs D 3 == added True   (my own exhaustive scan, not freepoints.py)
```

These match every stated count. The step B argument holds: 00, 01 and 11 are pairwise at distance 1 or 2. The description of orbit_ils.c in COMMANDS.md agrees with the source on all of these points: the three moves, the tabu length of 7-27 (7-12 at ≤ 1000 candidates), restart on stall, ILS_INIT, the xorshift generator seeded only from SEED, and output in lexicographic order. The helper-script usages agree with the scripts.

(d) Things outside the package are labelled as such. The other runs are described as "not part of this package". The original program copies are said to have been kept "under other file names in other folders". The derived N(3,11,7) and N(4,10,7) codes are named as "separate claims". One non-material point: the general Method line in HOW_WE_FOUND_IT.md also lists a technique this chain does not use (keeping two symbols of a ternary place). It describes the method in general, not a run.

(e) A grep of the package for AI systems, models, AI companies, host names, local absolute paths and e-mail addresses found nothing.

(f) README does not say the claim replaces an earlier pull request, so there was nothing to check.

## Problems found

None that are material.

## Reasoning

The object is 171 distinct words in {0,1}^2 x {0,1,2}^12 with minimum distance 7. An independent exhaustive check confirms this. The live table's lower bound for N(2,12,7) is 162, which 171 strictly exceeds, and 171 does not exceed the upper bound 432. The page was unchanged between the claimant's fetch and mine. The arXiv search on the day shows no value at or above 171. The bank text is exactly as quoted. The package's scope, credits, counts, settings and times agree with the live page, the logs, the code and my rerun.

pass: true
