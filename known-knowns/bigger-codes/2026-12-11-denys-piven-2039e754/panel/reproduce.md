# REPRODUCE verdict: constant-weight-codes, cell A(58,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T09:53:27Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker written from the definition (uint64_t words, __builtin_popcountll, cc -O3, all pairs, no sampling): header line skipped, every line exactly 5 characters (0-9, A-Z = 10-35, a-z = 36-61, + = 62, / = 63) with strictly increasing positions below 58, weight 5, all words distinct, minimum pairwise Hamming distance. Result on object/A-58-4-5-80989words.txt: M=80989, bad lines 0, duplicates 0, minimum distance 4 (required 4): VALID (all 3.28*10^9 pairs, under 4 s). sha256 of the object file is 2039e7548cd9109704f3a888d805b56fea9f629b9c8396e751cd9bd1b6b19007; it matches the 8-hex prefix in README and the full value in INDEX.csv. The table page (Bounds on A(n,4,5), list of longer codes) shows 80981 with label Piv for n=58, consistent with table_value in INDEX.csv; 80989 > 80981.

## 2. Package checker and corrupted copy
Copy of the package in a temp folder, `taskpolicy -b sh verify-it-yourself/run_checks.sh`: 80989 words, 80989 distinct, 3279568566 pairs (route 1 uses neighbourhoods: 21462085 lookups, 0 hits, minimum distance >= 4), route 2 404945 subsets of size 4, 0 clashes, all three planted bugs rejected, last line PASS (about 1.9 minutes wall time). No __pycache__ folder appeared.
Corrupted copies of the object: (a) one word replaced by a word at distance 2 from another word: my checker reports minimum distance 2, INVALID; check_cw.py prints "route 1: 10 ordered pairs at distance < 4", "route 2: 5 (t+1)-subsets occur in two words", FAIL. (b) one word replaced by a copy of another: my checker reports 1 duplicate, INVALID; check_cw.py prints "1 duplicate words", FAIL. Both rejected by both checkers.

## 3. Lineage
One plain curl of https://aeb.win.tue.nl/codes/cwc/d4/a58.4.5.80981H: line `$BASE=16`, 80981 hex words, all distinct, weight 5, within 58 bits; my checker: valid, minimum distance 4. Shared words with the object (words compared as integer bitmasks, positions decoded with the stated alphabet): 80082, equal to the 80082 claimed in README and COMMANDS.md.

## 4. Method smoke test and log
Built this package's how-we-built-it/hunt3.c with `cc -O3 -march=native -o hunt3 hunt3.c` (no errors). `./hunt3 58 4 5 start.txt out.txt 30 1` from the 80981 hex words printed "space 4582116, 265 neighbours per word, start 80981, after fill 80981, profile 0, cache off" and "start 80981 best 80981 iters 120768"; no out.txt written (no growth in 30 s; growth not required). Log logs/progress-58-4-5.log: 29 slices, per-line gains equal after-minus-before, chain without gaps, seconds sum to 8873, size chain 80981 -> 80982 -> 80983 -> 80985 -> 80986 -> 80987 -> 80989. All matches README and COMMANDS.md (29 slices, 8873 seconds).

## 5. Problems found
None material. Minor: the object's first line is a "#" comment header. The search cannot be replayed byte for byte, which COMMANDS.md states.

pass: true
