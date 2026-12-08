# REPRODUCE verdict: constant-weight-codes, cell A(25,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T07:09:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (written for this review, not part of the package; integers + popcount, all pairs, no sampling), parameters taken from the README title A(25,6,11) >= 8761:
`n=25 w=11 M=8761 bad=0 dup=0 mindist=6 need>=6 VALID`
(M counted from lines not starting with '#'; every line has length 25 over {0,1}, weight exactly 11, no duplicates, minimum distance over all 38373180 pairs.)
sha256 of the object file (shasum -a 256): 00948243a8eb93be79a56ae5cc6af8f705b898e3b3bc6670d21ff63c0e29c588
README prefix 00948243 and the full value in INDEX.csv: match.

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temp copy: sha256 line 00948243a8eb93be..., package checker reports 38373180 pairs, histogram {6: 660117, 8: 2669715, 10: 8016943, 12: 12042751, 14: 9598855, 16: 4357068, 18: 923992, 20: 100730, 22: 3009}; last line: PASS.
Corrupted copy A (last word replaced by a one-swap neighbour of word 1, so distance 2): own checker -> `n=25 w=11 M=8761 bad=0 dup=0 mindist=2 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh on the corrupted object -> FAIL.
Corrupted copy B (last word replaced by a duplicate of word 2): own checker -> `n=25 w=11 M=8761 bad=0 dup=1 mindist=0 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh -> FAIL.
(run_checks.sh also printed "planted bug 'pair at distance 2': rejected" among its built-in planted-bug tests.)

## 3. Lineage
Start code claimed: 8734 words, DrZuzzjen (@DrZuzzjen), pull request #567 (open): https://github.com/elder-plinius/V3R1T4S/pull/567
Source type: Brouwer hosted file (plain curl). Fetched copy checked with my checker: `n=25 w=11 M=8734 bad=0 dup=0 mindist=6 need>=6 VALID`.
Shared words recomputed (set intersection of object words with start-code words, bit i = coordinate i): 8065 of 8761; claimed in README and COMMANDS.md: 8065. Match.

## 4. Method smoke test and log
Smoke test (once, in a scratch folder outside the package, not per package): built hunt.c and vfy.c with `cc -O3 -march=native` (no errors). `./hunt 26 6 8 start.txt out.txt 30 1` from the Brouwer 3603 code printed `space 1562275, 4428 neighbours per word, start 3603, after fill 3603` and `start 3603 best 3603 iters 731072`; no out.txt written (documented: written only on growth). `./vfy 26 6 8` accepted the 3603 start code and the 3604 object of the A(26,6,8) package. A second 60 s run on A(26,6,13) from its 16254 start grew to 16266, wrote out.txt, and my checker accepted it (`n=26 w=13 M=16266 ... mindist=6 VALID`).
Log progress-25-6-11.log: 6 slices, 1506 s in total, size chain 8734 -> 8741 -> 8747 -> 8760 -> 8761, each slice starts at the previous slice's end. COMMANDS.md claims 6 slices, 1506 s, chain 8734 -> 8741 -> 8747 -> 8760 -> 8761. Consistent; last size 8761 = M 8761 (yes).

## 5. Problems found
- The start code (PR #567 object file) has no '#' header line and no hex; it is 8734 plain 0/1 rows and was read directly. No issue otherwise.
- Table lower bound 8733 for this cell was re-checked against a fresh fetch of https://aeb.win.tue.nl/codes/Andw.html (page sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, identical to the RECORD.md hash): matches.

pass: true
