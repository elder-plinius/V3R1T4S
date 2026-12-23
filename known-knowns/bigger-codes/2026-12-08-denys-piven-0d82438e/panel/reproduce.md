# REPRODUCE verdict: constant-weight-codes, cell A(22,4,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T07:09:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (written for this review, not part of the package; integers + popcount, all pairs, no sampling), parameters taken from the README title A(22,4,7) >= 8389:
`n=22 w=7 M=8389 bad=0 dup=0 mindist=4 need>=4 VALID`
(M counted from lines not starting with '#'; every line has length 22 over {0,1}, weight exactly 7, no duplicates, minimum distance over all 35183466 pairs.)
sha256 of the object file (shasum -a 256): 0d82438e418ad204a206d29cf495f9e85e47d8aa924cbc9f055c694bf0f5794d
README prefix 0d82438e and the full value in INDEX.csv: match.

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temp copy: sha256 line 0d82438e418ad204..., package checker reports 35183466 pairs, histogram {4: 516072, 6: 3200832, 8: 9933839, 10: 12962371, 12: 7241907, 14: 1328445}; last line: PASS.
Corrupted copy A (last word replaced by a one-swap neighbour of word 1, so distance 2): own checker -> `n=22 w=7 M=8389 bad=0 dup=0 mindist=2 need>=4 INVALID`; package check_cw.py -> FAIL; run_checks.sh on the corrupted object -> FAIL.
Corrupted copy B (last word replaced by a duplicate of word 2): own checker -> `n=22 w=7 M=8389 bad=0 dup=1 mindist=0 need>=4 INVALID`; package check_cw.py -> FAIL; run_checks.sh -> FAIL.
(run_checks.sh also printed "planted bug 'pair at distance 2': rejected" among its built-in planted-bug tests.)

## 3. Lineage
Start code claimed: 8356 words, Benjamin Meadows (@TheBenMeadows), pull request #1355 (open): https://github.com/elder-plinius/V3R1T4S/pull/1355
Source type: Brouwer hosted file (plain curl). Fetched copy checked with my checker: `n=22 w=7 M=8356 bad=0 dup=0 mindist=4 need>=4 VALID`.
Shared words recomputed (set intersection of object words with start-code words, bit i = coordinate i): 7251 of 8389; claimed in README and COMMANDS.md: 7251. Match.

## 4. Method smoke test and log
Smoke test (once, in a scratch folder outside the package, not per package): built hunt.c and vfy.c with `cc -O3 -march=native` (no errors). `./hunt 26 6 8 start.txt out.txt 30 1` from the Brouwer 3603 code printed `space 1562275, 4428 neighbours per word, start 3603, after fill 3603` and `start 3603 best 3603 iters 731072`; no out.txt written (documented: written only on growth). `./vfy 26 6 8` accepted the 3603 start code and the 3604 object of the A(26,6,8) package. A second 60 s run on A(26,6,13) from its 16254 start grew to 16266, wrote out.txt, and my checker accepted it (`n=26 w=13 M=16266 ... mindist=6 VALID`).
Log progress-22-4-7.log: 6 slices, 1506 s in total, size chain 8356 -> 8376 -> 8382 -> 8386 -> 8387 -> 8389, each slice starts at the previous slice's end. COMMANDS.md claims 6 slices, 1506 s, chain 8356 -> 8376 -> 8382 -> 8386 -> 8387 -> 8389. Consistent; last size 8389 = M 8389 (yes).

## 5. Problems found
- Table lower bound 8338 for this cell was re-checked against a fresh fetch of https://aeb.win.tue.nl/codes/Andw.html (page sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, identical to the RECORD.md hash): matches.

pass: true
