# REPRODUCE verdict: constant-weight-codes, cell A(28,8,10)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T07:09:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (written for this review, not part of the package; integers + popcount, all pairs, no sampling), parameters taken from the README title A(28,8,10) >= 2177:
`n=28 w=10 M=2177 bad=0 dup=0 mindist=8 need>=8 VALID`
(M counted from lines not starting with '#'; every line has length 28 over {0,1}, weight exactly 10, no duplicates, minimum distance over all 2368576 pairs.)
sha256 of the object file (shasum -a 256): 5f115443435946756e5d1df040537dd5e9234dea790d45537d93e58e642b628a
README prefix 5f115443 and the full value in INDEX.csv: match.

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temp copy: sha256 line 5f11544343594675..., package checker reports 2368576 pairs, histogram {8: 235692, 10: 225980, 12: 801860, 14: 624633, 16: 360314, 18: 110814, 20: 9283}; last line: PASS.
Corrupted copy A (last word replaced by a one-swap neighbour of word 1, so distance 2): own checker -> `n=28 w=10 M=2177 bad=0 dup=0 mindist=2 need>=8 INVALID`; package check_cw.py -> FAIL; run_checks.sh on the corrupted object -> FAIL.
Corrupted copy B (last word replaced by a duplicate of word 2): own checker -> `n=28 w=10 M=2177 bad=0 dup=1 mindist=0 need>=8 INVALID`; package check_cw.py -> FAIL; run_checks.sh -> FAIL.
(run_checks.sh also printed "planted bug 'pair at distance 2': rejected" among its built-in planted-bug tests.)

## 3. Lineage
Start code claimed: 2175 words, Benjamin Meadows (@TheBenMeadows), pull request #1346 (open): https://github.com/elder-plinius/V3R1T4S/pull/1346
Source type: Brouwer hosted file (plain curl). Fetched copy checked with my checker: `n=28 w=10 M=2175 bad=0 dup=0 mindist=8 need>=8 VALID`.
Shared words recomputed (set intersection of object words with start-code words, bit i = coordinate i): 1953 of 2177; claimed in README and COMMANDS.md: 1953. Match.

## 4. Method smoke test and log
Smoke test (once, in a scratch folder outside the package, not per package): built hunt.c and vfy.c with `cc -O3 -march=native` (no errors). `./hunt 26 6 8 start.txt out.txt 30 1` from the Brouwer 3603 code printed `space 1562275, 4428 neighbours per word, start 3603, after fill 3603` and `start 3603 best 3603 iters 731072`; no out.txt written (documented: written only on growth). `./vfy 26 6 8` accepted the 3603 start code and the 3604 object of the A(26,6,8) package. A second 60 s run on A(26,6,13) from its 16254 start grew to 16266, wrote out.txt, and my checker accepted it (`n=26 w=13 M=16266 ... mindist=6 VALID`).
Log progress-28-8-10.log: 5 slices, 1085 s in total, size chain 2175 -> 2176 -> 2177, each slice starts at the previous slice's end. COMMANDS.md claims 5 slices, 1085 s, chain 2175 -> 2176 -> 2177. Consistent; last size 2177 = M 2177 (yes).

## 5. Problems found
- Table lower bound 2167 for this cell was re-checked against a fresh fetch of https://aeb.win.tue.nl/codes/Andw.html (page sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, identical to the RECORD.md hash): matches.

pass: true
