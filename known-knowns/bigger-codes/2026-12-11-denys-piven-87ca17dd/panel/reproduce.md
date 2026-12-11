# REPRODUCE verdict: constant-weight-codes, cell A(40,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T09:53:27Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker written from the definition (uint64_t words, __builtin_popcountll, cc -O3, all pairs, no sampling): header line skipped, every line 40 characters of 0/1, character i = coordinate i, weight exactly 5, all words distinct (sorted comparison), minimum pairwise Hamming distance. Result on object/A-40-4-5-17513words.txt: M=17513, bad lines 0, duplicates 0, minimum distance 4 (required 4): VALID. sha256 of the object file (shasum -a 256) is 87ca17dd278f75b305d7715d17bd87c54c619fd768f7674119a09039265f4960; it matches the 8-hex prefix in README and the full value in INDEX.csv. The table page (Bounds on A(n,4,5), list of longer codes) shows 17504 with label Piv for n=40, consistent with table_value in INDEX.csv; 17513 > 17504.

## 2. Package checker and corrupted copy
Copy of the package in a temp folder, `taskpolicy -b sh verify-it-yourself/run_checks.sh`: 17513 words, 17513 distinct, 153343828 pairs, distance histogram {4: 1467264, 6: 15181659, 8: 61054338, 10: 75640567}, route 1 minimum distance 4, route 2 0 clashes, all three planted bugs rejected, last line PASS (about 5.7 minutes wall time). No __pycache__ folder appeared. The Johnson upper bound 17784 used in the script agrees with my own derivation (A(38,4,3)<=228, A(39,4,4)<=2223, A(40,4,5)<=17784).
Corrupted copies of the object: (a) one word replaced by a word at distance 2 from another word: my checker reports minimum distance 2, INVALID; check_cw.py prints "route 1: 3 pairs at distance < 4", "route 2: 3 (t+1)-subsets occur in two words", FAIL. (b) one word replaced by a copy of another (duplicate): my checker reports 1 duplicate, INVALID; check_cw.py prints "1 duplicate words", FAIL. Both rejected by both checkers.

## 3. Lineage
One plain curl of https://aeb.win.tue.nl/codes/cwc/d4/a40.4.5.17504H: line `$BASE=16`, then 17504 hex words, all distinct, all weight 5, all within 40 bits; my checker: valid code, minimum distance 4. Shared words with the object (set intersection of the integer words, bit i = coordinate i): 11752, equal to the 11752 claimed in README and COMMANDS.md. Check of the described first-gain lineage: the table's A(39,4,5) code (https://aeb.win.tue.nl/codes/cwc/d4/a39.4.5.15618H, 15618 words) shares 15348 words with the object, so the object does descend largely from that code with a zero coordinate appended (as HOW_WE_FOUND_IT.md says), and only 11752 from the 17504 start code; 2125 object words are in neither. The low shared count with the start code is explained by the stated lineage.

## 4. Method smoke test and log
Built this package's how-we-built-it/hunt3.c with `cc -O3 -march=native -o hunt3 hunt3.c` (no errors). `./hunt3 40 4 5 start.txt out.txt 30 1` from the 17504 hex words (without the header line) printed: "space 658008, 175 neighbours per word, start 17504, after fill 17504, profile 0, cache on" and "start 17504 best 17504 iters 220800"; no out.txt written (no growth in 30 s; growth is not required). Log logs/progress-40-4-5.log: 23 slices, per-line gains equal after-minus-before, consecutive lines chain without gaps, seconds sum to 6927, size chain 17504 -> 17506 -> 17508 -> 17511 -> 17512 -> 17513, first gain on the line marked `seed ext0`. All of this matches README and COMMANDS.md (23 slices, 6927 seconds).

## 5. Problems found
None material. Minor: the object's first line is a comment header starting with "#" (my checker skipped it; the package checker handles it). The search cannot be replayed byte for byte, which COMMANDS.md states.

pass: true
