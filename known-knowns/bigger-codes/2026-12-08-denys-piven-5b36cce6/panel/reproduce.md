# REPRODUCE verdict: constant-weight-codes, cell A(26,6,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T07:09:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (written for this review, not part of the package; integers + popcount, all pairs, no sampling), parameters taken from the README title A(26,6,8) >= 3604:
`n=26 w=8 M=3604 bad=0 dup=0 mindist=6 need>=6 VALID`
(M counted from lines not starting with '#'; every line has length 26 over {0,1}, weight exactly 8, no duplicates, minimum distance over all 6492606 pairs.)
sha256 of the object file (shasum -a 256): 5b36cce649025edccf70fad43396e52586be59acc39477450b428712abe760b5
README prefix 5b36cce6 and the full value in INDEX.csv: match.

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temp copy: sha256 line 5b36cce649025edc..., package checker reports 6492606 pairs, histogram {6: 270501, 8: 861819, 10: 2100070, 12: 2094196, 14: 1002545, 16: 163475}; last line: PASS.
Corrupted copy A (last word replaced by a one-swap neighbour of word 1, so distance 2): own checker -> `n=26 w=8 M=3604 bad=0 dup=0 mindist=2 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh on the corrupted object -> FAIL.
Corrupted copy B (last word replaced by a duplicate of word 2): own checker -> `n=26 w=8 M=3604 bad=0 dup=1 mindist=0 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh -> FAIL.
(run_checks.sh also printed "planted bug 'pair at distance 2': rejected" among its built-in planted-bug tests.)

## 3. Lineage
Start code claimed: 3603 words, the table's record code (label Pl): https://aeb.win.tue.nl/codes/cwc/d6/a26.6.8.3603H
Source type: Brouwer hosted file (plain curl). Fetched copy checked with my checker: `n=26 w=8 M=3603 bad=0 dup=0 mindist=6 need>=6 VALID`.
Shared words recomputed (set intersection of object words with start-code words, bit i = coordinate i): 3502 of 3604; claimed in README and COMMANDS.md: 3502. Match.

## 4. Method smoke test and log
Smoke test (once, in a scratch folder outside the package, not per package): built hunt.c and vfy.c with `cc -O3 -march=native` (no errors). `./hunt 26 6 8 start.txt out.txt 30 1` from the Brouwer 3603 code printed `space 1562275, 4428 neighbours per word, start 3603, after fill 3603` and `start 3603 best 3603 iters 731072`; no out.txt written (documented: written only on growth). `./vfy 26 6 8` accepted the 3603 start code and the 3604 object of the A(26,6,8) package. A second 60 s run on A(26,6,13) from its 16254 start grew to 16266, wrote out.txt, and my checker accepted it (`n=26 w=13 M=16266 ... mindist=6 VALID`).
Log progress-26-6-8.log: 4 slices, 664 s in total, size chain 3603 -> 3604, each slice starts at the previous slice's end. COMMANDS.md claims 4 slices, 664 s, chain 3603 -> 3604. Consistent; last size 3604 = M 3604 (yes).

## 5. Problems found
- Table lower bound 3603 for this cell was re-checked against a fresh fetch of https://aeb.win.tue.nl/codes/Andw.html (page sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, identical to the RECORD.md hash): matches.

pass: true
