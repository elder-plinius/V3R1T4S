# REPRODUCE verdict: constant-weight-codes, cell A(31,6,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-13T07:30:14Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (uint64_t, popcount, all pairs, cc -O3): object has 377 words, all 31 characters of 0/1, weight 5, 0 duplicates, minimum pairwise distance 6 (VALID). sha256 computed 2ae428343067e2a9802f963a32bf14de30167998b6bcaa4fc48a43d41508b262: matches the README prefix 2ae42834 and the full value in INDEX.csv. The 404-word seed (hex, bit i = coordinate i): 404 words, weight 5, no duplicates, min distance 6, a valid A(32,6,5) code.

## 2. Package checker and corrupted copy
run_checks.sh on a temp copy: last line PASS (sha256 ok, 377 distinct, 70,876 pairs, histogram {6: 13597, 8: 29193, 10: 28086}, both routes agree, 3 planted bugs rejected); no __pycache__ appeared. Corrupted copies: (a) one word replaced by a word at distance 2 from another: check_cw.py FAIL (exit 1), own checker mindist=2 INVALID; (b) one duplicated word: check_cw.py FAIL (exit 1), own checker dup=1 INVALID.

## 3. Lineage
Downloaded https://aeb.win.tue.nl/codes/cwc/d6/i31.5 ($EXEC cycle, 12 base rows of 31 chars); all cyclic shifts give 372 distinct words, a valid code (min distance 6). Also i32.5 (13 rows): 416 words, valid. Recomputed: object shares 0 words with the table's A(31,6,5) code (claimed 0); the 404-word code shares 0 words with the table's A(32,6,5) code (claimed none). Coordinate ones of the 404 code: minimum 47 at coordinate 31 (claimed 47, the fewest). Shortening on coordinate 31 gives 357 words (valid, distance 6; claimed 357). Object words in the shortened code: 294 (claimed 294).

## 4. Method smoke test and log
hunt3.c compiled as stated; ran ./hunt3 31 6 5 start.txt out.txt 30 1 from the 357 shortened words (taskpolicy -b). Output: start 357, reached 372 at 2 s, 377 at 8 s, final "start 357 best 377 iters 40128". out.txt: 377 words, valid by own checker (min distance 6). So the 357 -> 377 step reproduces within 30 s. Log progress-31-6-5.log: slice 12-13 03:58 "seed short0" 372 -> 377 (+5), later slices 377 -> 377, matching the chain 357 (seed) -> 377 in README/COMMANDS.md. Log progress-32-6-5.log: the slice 12-11 07:10 reached 404 against the table's 416, consistent with the seed description. The table page at fetch time lists the cell as 372 (label c) - 415.

## 5. Problems found
None material. Minor: the log's 372 "before" value on earlier slices is the table bound, as the log header states; the log's bookkeeping is slightly confusing but consistent.

pass: true
