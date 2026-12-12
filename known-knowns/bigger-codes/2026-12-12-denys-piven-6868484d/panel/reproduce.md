# REPRODUCE verdict: constant-weight-codes, cell A(41,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T11:09:43Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker written from the definition (C, uint64_t words, __builtin_popcountll, cc -O3): skips the one `#` description line, requires length 41 over the alphabet 0/1, weight exactly 5, all words distinct (sort and compare neighbours), and the Hamming distance of ALL pairs (no sampling) at least 4.
Result on the object: M=19583, format errors 0, duplicates 0, minimum pairwise distance 4, pairs below 4: 0. Own checker: OK.
sha256 of the object: 6868484dec9699d15110d60714390636e3d7d5d1ad04ffa1c4f4f1f07aa29006. It equals the full value in INDEX.csv and the 8-hex prefix 6868484d in README.

## 2. Package checker and corrupted copy
A copy of the package (without panel/) was run with `sh verify-it-yourself/run_checks.sh`: last line PASS (distance histogram over 191737153 pairs, route 1 minimum distance 4, route 2: 97915 subsets of size 4, 0 clashes, OK: A(41,4,5) >= 19583, PLANTED_BUGS: PASS); no __pycache__ folder appeared in the copy or in the package.
Corrupted copies of the object (one word replaced by a word at distance 2 from another word of the code, same weight; and one word replaced by a duplicate of another word):
- distance-2 copy: check_cw.py exit 1, last line FAIL (4 pairs at distance < 4; 4 subsets occur in two words); own checker: min distance 2, FAIL.
- duplicate copy: check_cw.py exit 1, last line FAIL (1 duplicate words, 1 pair at distance < 4); own checker: 1 duplicate, FAIL.

## 3. Lineage
Downloaded the claimant's A(40,4,5) code from the raw.githubusercontent.com link with one plain curl: 17513 hex words (no `$BASE` line), all distinct, bits below 40. Read as words of length 41 with coordinate 40 zero (hex unchanged) my checker confirms weight 5, minimum distance 4, a valid code of the stated size. Shared words with the object: 17030; claimed 17030. Match.
Downloaded the table's a39.4.5.15618H (label Ad): 15618 distinct hex words, valid code (weight 5, minimum distance 4 at length 39). Shared words with the object (words read with coordinates 39 and 40 zero): 15258; claimed 15258. Match.
The public table page cell for A(41,4,5) reads 19258<sup>p</sup> in the list for longer codes and the table's A(40,4,5) cell links a40.4.5.17504H with label Piv, as in README (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT).

## 4. Method smoke test and log
Built hunt3 from the package's hunt3.c (cc -O3 -march=native) and ran `./hunt3 41 4 5 start.txt out.txt 30 1` from the 17513 hex words (as taskpolicy -b). It accepted the start code and printed `start 17513 best 19567 iters 593344`, exit 0; out.txt was written ($BASE=16 line, then hex words): 19567 distinct words, 17135 of them start words. My checker on out.txt (length 41, weight 5): minimum distance 4, OK. So from the 17513-word seed 30 seconds reach 19567, consistent with the stated 17513 -> 19571 first slice of 300 seconds.
Log (progress-41-4-5.log): 25 slices, sum of seconds 7533, matching COMMANDS.md. The first 9 lines belong to the earlier line (18860 -> 19568 -> 19569 -> 19570); the slice 12-11 11:16:38 is `seed ext0` with 19570 -> 19571 (gain +1), then `seed best` slices 19571 -> 19576 -> 19579 -> 19581 -> 19582 -> 19583, each before equal to the previous after. The object's chain as stated in README/COMMANDS.md (17513 -> 19571 -> 19576 -> 19579 -> 19581 -> 19582 -> 19583) is consistent with the log, and the earlier line up to 19570 is separated as README and COMMANDS.md say.

## 5. Problems found
None that affect validity. Minor: the log gives only `seed ext0` for the 11:16 slice, so that it started from the 17513-word code (and not from the earlier 17504-word code) rests on the package's statement; the 30-second smoke run from 17513 words reaching 19567 supports it. Later `ext0` slices (12:05, 12:29, 14:15, 17:04, 19:57) reach sizes (19576, 19579) equal to the best held at the time; their start codes are not stated, which does not affect the object's chain (the object's gains come from `seed best` slices after 11:16).

pass: true
