# REPRODUCE verdict: constant-weight-codes, cell A(38,6,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T11:09:43Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker written from the definition (C, uint64_t words, __builtin_popcountll, cc -O3): skips the one `#` description line, requires length 38 over the alphabet 0/1, weight exactly 5, all words distinct (sort and compare neighbours), and the Hamming distance of ALL pairs (no sampling) at least 6.
Result on the object: M=736, format errors 0, duplicates 0, minimum pairwise distance 6, pairs below 6: 0. Own checker: OK.
sha256 of the object: 75687cbe0742ca9504dfee174f12466d989526239f9fcde829d5c6536ae2f3fd. It equals the full value in INDEX.csv and the 8-hex prefix 75687cbe in README.

## 2. Package checker and corrupted copy
A copy of the package (without panel/) was run with `sh verify-it-yourself/run_checks.sh`: last line PASS (distance histogram over 270480 pairs, route 1 minimum distance 6, route 2: 7360 subsets of size 3, 0 clashes, OK: A(38,6,5) >= 736, PLANTED_BUGS: PASS); no __pycache__ folder appeared in the copy or in the package.
Corrupted copies of the object (one word replaced by a word at distance 2 from another word of the code, same weight; and one word replaced by a duplicate of another word):
- distance-2 copy: check_cw.py exit 1, last line FAIL (6 pairs at distance < 6; 9 subsets occur in two words); own checker: min distance 2, FAIL.
- duplicate copy: check_cw.py exit 1, last line FAIL (1 duplicate words, 1 pair at distance < 6); own checker: 1 duplicate, FAIL.

## 3. Lineage
Downloaded the hosted A(37,6,5) code (a37.6.5.676H, label Di) with one plain curl: `$BASE=16` line, then 676 hex words, all distinct, bits below 37. Read as words of length 38 with coordinate 37 zero (hex unchanged) my checker confirms weight 5, minimum distance 6, a valid code of the stated size. The public table page shows 676<sup>Di</sup>-732 for A(37,6,5) and 714<sup>s</sup>-842 for A(38,6,5) (no hosted code), as in README (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT).
Shared words between object and start code: 592; claimed 592 in README and COMMANDS.md. Match. The object therefore shares only 592 of 676 start words, as stated, and the lineage is the one described (`seed ext0` slice from the zero-extended A(37,6,5) code).

## 4. Method smoke test and log
Built hunt3 from the package's hunt3.c (cc -O3 -march=native) and ran `./hunt3 38 6 5 start.txt out.txt 30 1` from the 676 hex words (as taskpolicy -b). It accepted the start code and printed `start 676 best 734 iters 28544`, exit 0; out.txt was written ($BASE=16 line, then hex words): 734 distinct words, 606 of them start words. My checker on out.txt (length 38, weight 5): minimum distance 6, OK. So 30 seconds from the 676 start words reach 734, close to the 735 the package reports for its 300-second first slice.
Log (progress-38-6-5.log): 14 slices, sum of seconds 4824, matching COMMANDS.md. The first 4 lines have 714 before the arrow (the table's bound, no code held; as COMMANDS.md says) with no gain; 12-11 11:42:58 is `seed ext0` 714 -> 735 (gain +21), 12:17:37 is `seed best` 735 -> 736, then 7 more slices without gain, each before equal to the previous after. The object's chain 676 -> 735 -> 736 in README/COMMANDS.md is consistent with the log (the log's own 714 baseline differs from the 676 start only in being the table's bound).

## 5. Problems found
None that affect validity. Minor: the log's `before` column starts at 714 (the table bound), not at the 676-word code that was the real start; the package says so in COMMANDS.md.

pass: true
