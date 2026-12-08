# REPRODUCE verdict: constant-weight-codes, cell A(23,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T07:09:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (written for this review, not part of the package; integers + popcount, all pairs, no sampling), parameters taken from the README title A(23,6,11) >= 3650:
`n=23 w=11 M=3650 bad=0 dup=0 mindist=6 need>=6 VALID`
(M counted from lines not starting with '#'; every line has length 23 over {0,1}, weight exactly 11, no duplicates, minimum distance over all 6659425 pairs.)
sha256 of the object file (shasum -a 256): 087cf8a86d1206e9c08255a00f630bf8b04d80b32b38c683b31036517d2f0471
README prefix 087cf8a8 and the full value in INDEX.csv: match.

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temp copy: sha256 line 087cf8a86d1206e9..., package checker reports 6659425 pairs, histogram {6: 248023, 8: 769975, 10: 1844259, 12: 2131527, 14: 1198256, 16: 415273, 18: 49555, 20: 1784, 22: 773}; last line: PASS.
Corrupted copy A (last word replaced by a one-swap neighbour of word 1, so distance 2): own checker -> `n=23 w=11 M=3650 bad=0 dup=0 mindist=2 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh on the corrupted object -> FAIL.
Corrupted copy B (last word replaced by a duplicate of word 2): own checker -> `n=23 w=11 M=3650 bad=0 dup=1 mindist=0 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh -> FAIL.
(run_checks.sh also printed "planted bug 'pair at distance 2': rejected" among its built-in planted-bug tests.)

## 3. Lineage
Start code claimed: 3649 words, the table's record code (label Mi): https://aeb.win.tue.nl/codes/cwc/d6/a23.6.11.3649H
Source type: Brouwer hosted file (plain curl). Fetched copy checked with my checker: `n=23 w=11 M=3649 bad=0 dup=0 mindist=6 need>=6 VALID`.
Shared words recomputed (set intersection of object words with start-code words, bit i = coordinate i): 3491 of 3650; claimed in README and COMMANDS.md: 3491. Match.

## 4. Method smoke test and log
Smoke test (once, in a scratch folder outside the package, not per package): built hunt.c and vfy.c with `cc -O3 -march=native` (no errors). `./hunt 26 6 8 start.txt out.txt 30 1` from the Brouwer 3603 code printed `space 1562275, 4428 neighbours per word, start 3603, after fill 3603` and `start 3603 best 3603 iters 731072`; no out.txt written (documented: written only on growth). `./vfy 26 6 8` accepted the 3603 start code and the 3604 object of the A(26,6,8) package. A second 60 s run on A(26,6,13) from its 16254 start grew to 16266, wrote out.txt, and my checker accepted it (`n=26 w=13 M=16266 ... mindist=6 VALID`).
Log progress-23-6-11.log: 5 slices, 965 s in total, size chain 3649 -> 3650, each slice starts at the previous slice's end. COMMANDS.md claims 5 slices, 965 s, chain 3649 -> 3650. Consistent; last size 3650 = M 3650 (yes).

## 5. Problems found
- Table lower bound 3649 for this cell was re-checked against a fresh fetch of https://aeb.win.tue.nl/codes/Andw.html (page sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, identical to the RECORD.md hash): matches.

pass: true
