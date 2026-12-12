# REPRODUCE verdict: constant-weight-codes, cell A(52,6,6)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T11:17:52Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (uint64_t, __builtin_popcountll, cc -O3), all pairs, n=52 d=6 w=6 from the README title.
- words=12713, bad (length/alphabet/weight)=0, duplicates=0, minimum distance=6 (need >= 6) -> VALID
- distance histogram over 80,803,828 pairs: d=6: 1368993, d=8: 9624793, d=10: 32759367, d=12: 37050675
- sha256 of object: 8bda10e1d8c3b9e757648fdab8ca7b945a16a5e0e1248fc8acd53074e5d08065; equals the README prefix 8bda10e1 and the full value in INDEX.csv.
- Header line starts with '#', one word per line, 52 characters each: as described.

## 2. Package checker and corrupted copy
- `sh verify-it-yourself/run_checks.sh` in a copy (taskpolicy -b): sha256 matches, words 12713 distinct, pairs 80803828, same histogram as mine, route 1 min distance 6, route 2: 190695 4-subsets, 0 clashes, OK: A(52,6,6) >= 12713, three planted bugs rejected, last line PASS (about 178 s wall).
- Corrupted copy A (one word replaced by a word at distance 2 from another): my checker mindist=2 INVALID (histogram shows d=2:1, d=4:5); package check_cw.py: "route 1: 6 pairs at distance < 6", "route 2: 10 (t+1)-subsets occur in two words", FAIL. run_checks.sh on the corrupted object file: "sha256 differs", FAIL.
- Corrupted copy B (one word duplicated): my checker dup=1 mindist=0 INVALID; check_cw.py "1 duplicate words", "1 pairs at distance < 6", FAIL.

## 3. Lineage
- Downloaded https://aeb.win.tue.nl/codes/cwc/d6/a52.6.6.12712H with one curl: first line `$BASE=16`, then 12712 hex words.
- Start code: 12712 distinct words, all weight 6, fit in 52 bits; my checker (converted to 0/1 form): min distance 6, VALID.
- Shared words with the object (set intersection of 64-bit values): 12463; object size 12713; start size 12712. Claim "shares 12463 of its 12713 words" is correct.

## 4. Method smoke test and log
- Built hunt3.c with `cc -O3 -march=native -o hunt3 hunt3.c` without errors.
- Start code https://aeb.win.tue.nl/codes/cwc/d8/a36.8.7.768H (768 words after dropping the `$BASE=16` line).
- `taskpolicy -b ./hunt3 36 8 7 start.txt out.txt 30 1` printed: "space 8347680, 136619 neighbours per word, start 768, after fill 768, profile 0, cache off", "it 83 best 769 (16 s)", "it 155 best 770 (27 s)", "start 768 best 770 iters 192".
- out.txt written (hex, with `$BASE=16` header); converted and checked with my checker: 770 words, 0 bad, 0 duplicates, min distance 8 (need >= 8), VALID.
- Log logs/progress-52-6-6.log: 4 slices, 332 s, 329 s, 329 s, 340 s (sum 1330 s, matches COMMANDS.md "1330 seconds in total"); sizes 12712 -> 12712, 12712 -> 12712, 12712 -> 12712, 12712 -> 12713. Start 12712 and last size 12713 = M, consistent with the claimed chain 12712 -> 12713.

## 5. Problems found
- Minor: the log sizes are non-decreasing but not strictly increasing; three of four slices gained +0 (the single +1 is in the last slice). This agrees with COMMANDS.md ("sizes 12712 -> 12713") and is not a defect.
- Minor: the log is a summary (one line per slice), so it cannot independently confirm the search path; the claim rests on the object and checker, as the package itself states.
- Minor: long_hunt.py needs a local table JSON not in the package (stated in COMMANDS.md); not needed for validity.
- No material problems: object valid, sha256 matches, lineage count exact, checker and corruption tests behave as required.

pass: true
