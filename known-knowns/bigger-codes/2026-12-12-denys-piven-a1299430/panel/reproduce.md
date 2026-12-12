# REPRODUCE verdict: constant-weight-codes, cell A(31,8,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T11:09:43Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker written from the definition (C, uint64_t words, __builtin_popcountll, cc -O3): skips the one `#` description line, requires length 31 over the alphabet 0/1, weight exactly 8, all words distinct (sort and compare neighbours), and the Hamming distance of ALL pairs (no sampling) at least 8.
Result on the object: M=1375, format errors 0, duplicates 0, minimum pairwise distance 8, pairs below 8: 0. Own checker: OK.
sha256 of the object: a12994307162060957b61a04127d82992b24d31520bd83e29e406a37ade04fb1. It equals the full value in INDEX.csv and the 8-hex prefix a1299430 in README.

## 2. Package checker and corrupted copy
A copy of the package (without panel/) was run with `sh verify-it-yourself/run_checks.sh`: last line PASS (distance histogram over 944625 pairs, route 1 minimum distance 8, route 2: 77000 subsets of size 5, 0 clashes, OK: A(31,8,8) >= 1375, PLANTED_BUGS: PASS); no __pycache__ folder appeared in the copy or in the package.
Corrupted copies of the object (one word replaced by a word at distance 2 from another word of the code, same weight; and one word replaced by a duplicate of another word):
- distance-2 copy: check_cw.py exit 1, last line FAIL (30 pairs at distance < 8; 50 subsets occur in two words); own checker: min distance 2, FAIL.
- duplicate copy: check_cw.py exit 1, last line FAIL (1 duplicate words, 1 pair at distance < 8); own checker: 1 duplicate, FAIL.

## 3. Lineage
The table's start code (a31.8.8.1366H, label Car) downloaded with one plain curl: `$BASE=16` line, then 1366 hex words, all distinct, bits below 31; my checker confirms weight 8, minimum distance 8, a valid code of the stated size. The public table page cell reads 1366<sup>Car</sup> (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT), as in README. Shared words between object and this start code: 0; claimed 0 in README and COMMANDS.md. Match (the package states plainly that the object does not descend from it).
The real seed: downloaded a32.8.8.1713H (1713 hex words, all distinct, bits below 32, label Lin). Ones per coordinate: coordinate 27 has 388 ones, the minimum (the next lowest are 390 at coordinate 31 and 404 at coordinates 24 and 26), so coordinate 27 is the coordinate with the fewest ones. Keeping the words with a zero at coordinate 27 and deleting it gives 1325 distinct words (claimed 1325); my checker confirms they form a valid code (length 31, weight 8, minimum distance 8). Shared words with the object: 1075; claimed 1075. Match.
Cross-check of the lineage: the shortenings on the other 31 coordinates share at most 879 words with the object (coordinate 26), so the object does lie over the coordinate-27 shortening; the log line says only `seed short0` without the coordinate, so that the slice used coordinate 27 is supported by this overlap, not by the log itself.

## 4. Method smoke test and log
Built hunt3 from the package's hunt3.c (cc -O3 -march=native) and ran `./hunt3 31 8 8 start.txt out.txt 30 1` from the 1366 hex words of the table's code (as taskpolicy -b). It accepted the start as a valid code (space 7888725, 106444 neighbours per word) and printed `start 1366 best 1366 iters 4864`, exit 0. No growth in 30 s, so out.txt was not written; validity of a grown code could not be checked. Growth was not required. The smoke test uses the table's start code, not the object's actual seed (the shortened code).
Log (progress-31-8-8.log): 20 slices, sum of seconds 6788, chain 1366 -> 1371 -> 1374 -> 1375, each gain equal to after minus before, each before equal to the previous after. The first slice (21:37 on 12-10) is `seed best` from the 1366 table code with no gain; the 02:07 slice on 12-11 is `seed short0 reached 1371` (gain +5), as stated in README/COMMANDS.md; 1371 -> 1374 and 1374 -> 1375 are `seed best` slices. README/COMMANDS.md say 20 slices, 6788 seconds, sizes 1366 -> 1371 -> 1374 -> 1375. Match.

## 5. Problems found
None that affect validity. Minor: the log does not record which coordinate the `short0` seed shortened; the 1075 shared words with the coordinate-27 shortening (the highest overlap of all 32 coordinates) support the stated lineage. The smoke run did not grow the code.

pass: true
