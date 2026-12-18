# REPRODUCE verdict: constant-weight-codes, cell A(25,6,12)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T07:09:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (written for this review, not part of the package; integers + popcount, all pairs, no sampling), parameters taken from the README title A(25,6,12) >= 9915:
`n=25 w=12 M=9915 bad=0 dup=0 mindist=6 need>=6 VALID`
(M counted from lines not starting with '#'; every line has length 25 over {0,1}, weight exactly 12, no duplicates, minimum distance over all 49148655 pairs.)
sha256 of the object file (shasum -a 256): 9dd33b28f1346c7eb8b625f3600f63cb004fc43f0e4e8cfe1a52f7a223aeb033
README prefix 9dd33b28 and the full value in INDEX.csv: match.

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temp copy: sha256 line 9dd33b28f1346c7e..., package checker reports 49148655 pairs, histogram {6: 712042, 8: 3281831, 10: 9510595, 12: 15188576, 14: 12768298, 16: 5982728, 18: 1528276, 20: 163347, 22: 12893, 24: 69}; last line: PASS.
Corrupted copy A (last word replaced by a one-swap neighbour of word 1, so distance 2): own checker -> `n=25 w=12 M=9915 bad=0 dup=0 mindist=2 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh on the corrupted object -> FAIL.
Corrupted copy B (last word replaced by a duplicate of word 2): own checker -> `n=25 w=12 M=9915 bad=0 dup=1 mindist=0 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh -> FAIL.
(run_checks.sh also printed "planted bug 'pair at distance 2': rejected" among its built-in planted-bug tests.)

## 3. Lineage
Start code claimed: 9910 words, the table's record code (label Cha): https://aeb.win.tue.nl/codes/cwc/d6/a25.6.12.9910H
Source type: Brouwer hosted file (plain curl). Fetched copy checked with my checker: `n=25 w=12 M=9910 bad=0 dup=0 mindist=6 need>=6 VALID`.
Shared words recomputed (set intersection of object words with start-code words, bit i = coordinate i): 9653 of 9915; claimed in README and COMMANDS.md: 9653. Match.

## 4. Method smoke test and log
Smoke test (once, in a scratch folder outside the package, not per package): built hunt.c and vfy.c with `cc -O3 -march=native` (no errors). `./hunt 26 6 8 start.txt out.txt 30 1` from the Brouwer 3603 code printed `space 1562275, 4428 neighbours per word, start 3603, after fill 3603` and `start 3603 best 3603 iters 731072`; no out.txt written (documented: written only on growth). `./vfy 26 6 8` accepted the 3603 start code and the 3604 object of the A(26,6,8) package. A second 60 s run on A(26,6,13) from its 16254 start grew to 16266, wrote out.txt, and my checker accepted it (`n=26 w=13 M=16266 ... mindist=6 VALID`).
Log progress-25-6-12.log: 4 slices, 784 s in total, size chain 9910 -> 9911 -> 9915, each slice starts at the previous slice's end. COMMANDS.md claims 4 slices, 784 s, chain 9910 -> 9911 -> 9915. Consistent; last size 9915 = M 9915 (yes).

## 5. Problems found
- Table lower bound 9910 for this cell was re-checked against a fresh fetch of https://aeb.win.tue.nl/codes/Andw.html (page sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, identical to the RECORD.md hash): matches.

pass: true
