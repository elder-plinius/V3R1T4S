# REPRODUCE verdict: constant-weight-codes, cell A(41,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T09:53:27Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker written from the definition (uint64_t words, __builtin_popcountll, cc -O3, all pairs, no sampling): header line skipped, every line 41 characters of 0/1, character i = coordinate i, weight exactly 5, all words distinct, minimum pairwise Hamming distance. Result on object/A-41-4-5-19570words.txt: M=19570, bad lines 0, duplicates 0, minimum distance 4 (required 4): VALID. sha256 of the object file is bc33a7d77935616048484b9f077fdb3bae2710975e8c9f6c7dc9eee92c840c77; it matches the 8-hex prefix in README and the full value in INDEX.csv. The table page (Bounds on A(n,4,5), list of longer codes) shows 19258 with label p for n=41, consistent with table_value in INDEX.csv; 19570 > 19258.

## 2. Package checker and corrupted copy
Copy of the package in a temp folder, `taskpolicy -b sh verify-it-yourself/run_checks.sh`: 19570 words, 19570 distinct, 191482665 pairs, distance histogram {4: 1704155, 6: 18171751, 8: 75318681, 10: 96288078}, route 1 minimum distance 4, route 2 0 clashes, all three planted bugs rejected, last line PASS (about 6.6 minutes wall time). No __pycache__ folder appeared.
Corrupted copies of the object: (a) one word replaced by a word at distance 2 from another word: my checker reports minimum distance 2, INVALID; check_cw.py prints "route 1: 5 pairs at distance < 4", "route 2: 5 (t+1)-subsets occur in two words", FAIL. (b) one word replaced by a copy of another: my checker reports 1 duplicate, INVALID; check_cw.py prints "1 duplicate words", FAIL. Both rejected by both checkers.

## 3. Lineage
One plain curl of https://aeb.win.tue.nl/codes/cwc/d4/a40.4.5.17504H: line `$BASE=16`, 17504 hex words, all distinct, weight 5, within 40 bits (so valid as words of length 41 with coordinate 40 zero); my checker with n=41: valid, minimum distance 4. Shared words with the object: 17023, equal to the 17023 claimed in README and COMMANDS.md. COMMANDS.md says the first log line goes 18860 -> 19568, where 18860 is an older smaller code of the claimant not used by that slice; the log's first line indeed shows 18860 before the arrow and `seed ext0`.

## 4. Method smoke test and log
Built this package's how-we-built-it/hunt3.c with `cc -O3 -march=native -o hunt3 hunt3.c` (no errors). `./hunt3 41 4 5 start.txt out.txt 30 1` from the 17504 hex words printed "start 17504 best 19556 iters 213312" (progress lines "it N best M (t s)" up to 19556). out.txt was written (first line `$BASE=16`, then hex words); with the header removed my checker reports M=19556, bad 0, duplicates 0, minimum distance 4: VALID. Log logs/progress-41-4-5.log: 9 slices, per-line gains equal after-minus-before, chain without gaps, seconds sum to 2711, size chain 18860 -> 19568 -> 19569 -> 19570 (first line 18860 -> 19568 on `seed ext0`); README/COMMANDS.md state 17504 -> 19568 -> 19569 -> 19570, 9 slices, 2711 seconds, and explain the 18860 in the first line. Consistent; my 30 s run from the same start reached 19556, in line with the first slice reaching 19568 in 302 s.

## 5. Problems found
None material. Minor: the log's first line starts from 18860 while README gives the chain from 17504; COMMANDS.md explains this. The object's first line is a "#" comment header. The search cannot be replayed byte for byte, which COMMANDS.md states.

pass: true
