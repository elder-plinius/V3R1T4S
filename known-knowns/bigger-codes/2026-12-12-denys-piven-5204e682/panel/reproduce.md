# REPRODUCE verdict: constant-weight-codes, cell A(49,6,6)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T11:09:43Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker written from the definition (C, uint64_t words, __builtin_popcountll, cc -O3): skips the one `#` description line, requires length 49 over the alphabet 0/1, weight exactly 6, all words distinct (sort and compare neighbours), and the Hamming distance of ALL pairs (no sampling) at least 6.
Result on the object: M=10138, format errors 0, duplicates 0, minimum pairwise distance 6, pairs below 6: 0. Own checker: OK.
sha256 of the object: 5204e682605e985affde046221a468768fdd2c48f928cd22a7c010cd3288ac85. It equals the full value in INDEX.csv and the 8-hex prefix 5204e682 in README.

## 2. Package checker and corrupted copy
A copy of the package (without panel/) was run with `sh verify-it-yourself/run_checks.sh`: last line PASS (distance histogram over 51384453 pairs, route 1 minimum distance 6, route 2: 152070 subsets of size 4, 0 clashes, OK: A(49,6,6) >= 10138, PLANTED_BUGS: PASS); no __pycache__ folder appeared in the copy or in the package.
Corrupted copies of the object (one word replaced by a word at distance 2 from another word of the code, same weight; and one word replaced by a duplicate of another word):
- distance-2 copy: check_cw.py exit 1, last line FAIL (8 pairs at distance < 6; 12 subsets occur in two words); own checker: min distance 2, FAIL.
- duplicate copy: check_cw.py exit 1, last line FAIL (1 duplicate words, 1 pair at distance < 6); own checker: 1 duplicate, FAIL.

## 3. Lineage
Downloaded the hosted start code (a49.6.6.10135H) with one plain curl: `$BASE=16` line, then 10135 hex words, all distinct, all bits below 49; my checker (read as 0/1 words of length 49) confirms weight 6 and minimum distance 6, so it is a valid code of the stated size. The public table page cell reads 10135<sup>Piv</sup>-13793 (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT), as in README; the label Piv is the claimant's own earlier code, as stated.
Shared words between object and start code (bit i = coordinate i): 9841; claimed 9841 in README and COMMANDS.md. Match.
The package states earlier closed PRs #1406, #1421 and the open PR #1432 (10137) of the same author; I could not check these on GitHub (not part of the package, not looked up).

## 4. Method smoke test and log
Built hunt3 from the package's hunt3.c (cc -O3 -march=native) and ran `./hunt3 49 6 6 start.txt out.txt 30 1` from the 10135 hex words (as taskpolicy -b). It accepted the start as a valid code (space 13983816, 13803 neighbours per word) and printed `start 10135 best 10135 iters 9920`, exit 0. No growth in 30 s, so out.txt was not written; validity of a grown code could not be checked. Growth was not required.
Log (progress-49-6-6.log): 22 slices, sum of seconds 7200, chain 10135 -> 10136 -> 10137 -> 10138, each gain equal to after minus before, each before equal to the previous after. README/COMMANDS.md say 22 slices, 7200 seconds, sizes 10135 -> 10136 -> 10137 -> 10138. Match. The first 4 slices are from long_hunt.py (always from the best code held), later ones from smart_hunt.py; the header explains this.

## 5. Problems found
None that affect validity. Minor: the claim that the 10137-word PR #1432 will be closed after filing could not be checked; the smoke run did not grow the code, so no output file was available to check.

pass: true
