# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T07:09:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (written for this review, not part of the package; integers + popcount, all pairs, no sampling), parameters taken from the README title A(26,6,11) >= 12723:
`n=26 w=11 M=12723 bad=0 dup=0 mindist=6 need>=6 VALID`
(M counted from lines not starting with '#'; every line has length 26 over {0,1}, weight exactly 11, no duplicates, minimum distance over all 80931003 pairs.)
sha256 of the object file (shasum -a 256): ef919dfaa8d85c3fa0b22c2470f963f786440ceee53fb82f0d1d1b8e6131254e
README prefix ef919dfa and the full value in INDEX.csv: match.

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temp copy: sha256 line ef919dfaa8d85c3f..., package checker reports 80931003 pairs, histogram {6: 984595, 8: 4576009, 10: 14679142, 12: 24414836, 14: 21980740, 16: 11127661, 18: 2809235, 20: 345135, 22: 13650}; last line: PASS.
Corrupted copy A (last word replaced by a one-swap neighbour of word 1, so distance 2): own checker -> `n=26 w=11 M=12723 bad=0 dup=0 mindist=2 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh on the corrupted object -> FAIL.
Corrupted copy B (last word replaced by a duplicate of word 2): own checker -> `n=26 w=11 M=12723 bad=0 dup=1 mindist=0 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh -> FAIL.
(run_checks.sh also printed "planted bug 'pair at distance 2': rejected" among its built-in planted-bug tests.)

## 3. Lineage
Start code claimed: 12548 words, our own 12548-word code (descended from the table's 12504-word code by Benjamin Meadows; an earlier 12544-word version is pull request #1364, to be closed in favour of this package): https://github.com/DenysPiven/constant-weight-codes/blob/aa65193/codes/d6/a26.6.11.12548.txt
Source type: raw GitHub file https://raw.githubusercontent.com/DenysPiven/constant-weight-codes/aa65193/codes/d6/a26.6.11.12548.txt (plain curl). Fetched copy checked with my checker: `n=26 w=11 M=12548 bad=0 dup=0 mindist=6 need>=6 VALID`.
Shared words recomputed (set intersection of object words with start-code words, bit i = coordinate i): 9594 of 12723; claimed in README and COMMANDS.md: 9594. Match. Shared with the table 12504-word code (Brouwer file a26.6.11.12504H): 9751, claimed 9751, match.

## 4. Method smoke test and log
Smoke test (once, in a scratch folder outside the package, not per package): built hunt.c and vfy.c with `cc -O3 -march=native` (no errors). `./hunt 26 6 8 start.txt out.txt 30 1` from the Brouwer 3603 code printed `space 1562275, 4428 neighbours per word, start 3603, after fill 3603` and `start 3603 best 3603 iters 731072`; no out.txt written (documented: written only on growth). `./vfy 26 6 8` accepted the 3603 start code and the 3604 object of the A(26,6,8) package. A second 60 s run on A(26,6,13) from its 16254 start grew to 16266, wrote out.txt, and my checker accepted it (`n=26 w=13 M=16266 ... mindist=6 VALID`).
Log progress-26-6-11.log: 4 slices, 904 s in total, size chain 12668 -> 12693 -> 12709 -> 12723, each slice starts at the previous slice's end. COMMANDS.md claims 4 slices, 904 s, chain 12548 -> 12668 -> 12693 -> 12709 -> 12723. Consistent; last size 12723 = M 12723 (yes).

## 5. Problems found
- The log starts at 12668 (the sequence 12548 -> 12668 is a 60 s test run on 2026-12-07 outside the log, disclosed in COMMANDS.md); this part of the chain 12548 -> 12668 cannot be checked from the package. The 12548-word start code is the author's own file at a pinned commit and was fetched and is valid; the 12504 table code was fetched and the claimed overlap 9751 was reproduced.
- Table lower bound 12504 for this cell was re-checked against a fresh fetch of https://aeb.win.tue.nl/codes/Andw.html (page sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, identical to the RECORD.md hash): matches.

pass: true
