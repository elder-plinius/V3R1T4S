# REPRODUCE verdict: constant-weight-codes, cell A(22,4,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T07:09:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (written for this review, not part of the package; integers + popcount, all pairs, no sampling), parameters taken from the README title A(22,4,8) >= 16572:
`n=22 w=8 M=16572 bad=0 dup=0 mindist=4 need>=4 VALID`
(M counted from lines not starting with '#'; every line has length 22 over {0,1}, weight exactly 8, no duplicates, minimum distance over all 137307306 pairs.)
sha256 of the object file (shasum -a 256): 9fe4de126ae77e507a643ede45775001e12e3cb53c6747a9420549fe2c50ad39
README prefix 9fe4de12 and the full value in INDEX.csv: match.

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temp copy: sha256 line 9fe4de126ae77e50..., package checker reports 137307306 pairs, histogram {4: 1262397, 6: 8455942, 8: 30467219, 10: 47844883, 12: 36222562, 14: 11758323, 16: 1295980}; last line: PASS.
Corrupted copy A (last word replaced by a one-swap neighbour of word 1, so distance 2): own checker -> `n=22 w=8 M=16572 bad=0 dup=0 mindist=2 need>=4 INVALID`; package check_cw.py -> FAIL; run_checks.sh on the corrupted object -> FAIL.
Corrupted copy B (last word replaced by a duplicate of word 2): own checker -> `n=22 w=8 M=16572 bad=0 dup=1 mindist=0 need>=4 INVALID`; package check_cw.py -> FAIL; run_checks.sh -> FAIL.
(run_checks.sh also printed "planted bug 'pair at distance 2': rejected" among its built-in planted-bug tests.)

## 3. Lineage
Start code claimed: 16545 words, Benjamin Meadows (@TheBenMeadows), pull request #1356 (open): https://github.com/elder-plinius/V3R1T4S/pull/1356
Source type: Brouwer hosted file (plain curl). Fetched copy checked with my checker: `n=22 w=8 M=16545 bad=0 dup=0 mindist=4 need>=4 VALID`.
Shared words recomputed (set intersection of object words with start-code words, bit i = coordinate i): 14736 of 16572; claimed in README and COMMANDS.md: 14736. Match.

## 4. Method smoke test and log
Smoke test (once, in a scratch folder outside the package, not per package): built hunt.c and vfy.c with `cc -O3 -march=native` (no errors). `./hunt 26 6 8 start.txt out.txt 30 1` from the Brouwer 3603 code printed `space 1562275, 4428 neighbours per word, start 3603, after fill 3603` and `start 3603 best 3603 iters 731072`; no out.txt written (documented: written only on growth). `./vfy 26 6 8` accepted the 3603 start code and the 3604 object of the A(26,6,8) package. A second 60 s run on A(26,6,13) from its 16254 start grew to 16266, wrote out.txt, and my checker accepted it (`n=26 w=13 M=16266 ... mindist=6 VALID`).
Log progress-22-4-8.log: 5 slices, 1205 s in total, size chain 16545 -> 16563 -> 16566 -> 16571 -> 16572, each slice starts at the previous slice's end. COMMANDS.md claims 5 slices, 1205 s, chain 16545 -> 16563 -> 16566 -> 16571 -> 16572. Consistent; last size 16572 = M 16572 (yes).

## 5. Problems found
- Table lower bound 16527 for this cell was re-checked against a fresh fetch of https://aeb.win.tue.nl/codes/Andw.html (page sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, identical to the RECORD.md hash): matches.

pass: true
