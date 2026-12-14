# REPRODUCE verdict: constant-weight-codes, cell A(26,6,13)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T07:09:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (written for this review, not part of the package; integers + popcount, all pairs, no sampling), parameters taken from the README title A(26,6,13) >= 16378:
`n=26 w=13 M=16378 bad=0 dup=0 mindist=6 need>=6 VALID`
(M counted from lines not starting with '#'; every line has length 26 over {0,1}, weight exactly 13, no duplicates, minimum distance over all 134111253 pairs.)
sha256 of the object file (shasum -a 256): ec82f3c26c0d975b3d74bd3691f2923ce672f22be224a5ea7f5f895509088191
README prefix ec82f3c2 and the full value in INDEX.csv: match.

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temp copy: sha256 line ec82f3c26c0d975b..., package checker reports 134111253 pairs, histogram {6: 1275153, 8: 6550509, 10: 21353663, 12: 38402855, 14: 37716071, 16: 21116645, 18: 6603558, 20: 1014699, 22: 75151, 24: 2774, 26: 175}; last line: PASS.
Corrupted copy A (last word replaced by a one-swap neighbour of word 1, so distance 2): own checker -> `n=26 w=13 M=16378 bad=0 dup=0 mindist=2 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh on the corrupted object -> FAIL.
Corrupted copy B (last word replaced by a duplicate of word 2): own checker -> `n=26 w=13 M=16378 bad=0 dup=1 mindist=0 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh -> FAIL.
(run_checks.sh also printed "planted bug 'pair at distance 2': rejected" among its built-in planted-bug tests.)

## 3. Lineage
Start code claimed: 16254 words, the table's record code (label Cha): https://aeb.win.tue.nl/codes/cwc/d6/a26.6.13.16254H
Source type: Brouwer hosted file (plain curl). Fetched copy checked with my checker: `n=26 w=13 M=16254 bad=0 dup=0 mindist=6 need>=6 VALID`.
Shared words recomputed (set intersection of object words with start-code words, bit i = coordinate i): 523 of 16378; claimed in README and COMMANDS.md: 13544. MISMATCH in the literal orientation (see section 5). Complement orientation gives 13544, matching the claim.

## 4. Method smoke test and log
Smoke test (once, in a scratch folder outside the package, not per package): built hunt.c and vfy.c with `cc -O3 -march=native` (no errors). `./hunt 26 6 8 start.txt out.txt 30 1` from the Brouwer 3603 code printed `space 1562275, 4428 neighbours per word, start 3603, after fill 3603` and `start 3603 best 3603 iters 731072`; no out.txt written (documented: written only on growth). `./vfy 26 6 8` accepted the 3603 start code and the 3604 object of the A(26,6,8) package. A second 60 s run on A(26,6,13) from its 16254 start grew to 16266, wrote out.txt, and my checker accepted it (`n=26 w=13 M=16266 ... mindist=6 VALID`).
Log progress-26-6-13.log: 11 slices, 3016 s in total, size chain 16254 -> 16273 -> 16307 -> 16322 -> 16348 -> 16353 -> 16360 -> 16371 -> 16376 -> 16377 -> 16378, each slice starts at the previous slice's end. COMMANDS.md claims 11 slices, 3016 s, chain 16254 -> 16273 -> 16307 -> 16322 -> 16348 -> 16353 -> 16360 -> 16371 -> 16376 -> 16377 -> 16378. Consistent; last size 16378 = M 16378 (yes).

## 5. Problems found
- Lineage count depends on orientation: reading the hosted file a26.6.13.16254H literally (hex, bit i = coordinate i) gives 523 shared words, not the claimed 13544. The claimed 13544 is reproduced only after complementing every word of the hosted start code (bitwise NOT within 26 bits; w=13 is self-complementary in weight). The start code is valid in both orientations and the object is valid; so the claim is true up to complementation, but README/COMMANDS.md do not say that the start code was complemented. This misstates the stated convention (bit i = coordinate i) but does not affect validity, size, or sha256. Minor, not failing.
- Table lower bound 16254 for this cell was re-checked against a fresh fetch of https://aeb.win.tue.nl/codes/Andw.html (page sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, identical to the RECORD.md hash): matches.

pass: true
