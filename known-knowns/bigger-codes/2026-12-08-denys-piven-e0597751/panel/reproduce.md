# REPRODUCE verdict: constant-weight-codes, cell A(28,6,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-08T07:09:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (written for this review, not part of the package; integers + popcount, all pairs, no sampling), parameters taken from the README title A(28,6,8) >= 6360:
`n=28 w=8 M=6360 bad=0 dup=0 mindist=6 need>=6 VALID`
(M counted from lines not starting with '#'; every line has length 28 over {0,1}, weight exactly 8, no duplicates, minimum distance over all 20221620 pairs.)
sha256 of the object file (shasum -a 256): e05977513ebac010b667d7ff7efb9639c74a1cc69df1c648123edd0c13183a1e
README prefix e0597751 and the full value in INDEX.csv: match.

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temp copy: sha256 line e05977513ebac010..., package checker reports 20221620 pairs, histogram {6: 624046, 8: 2211668, 10: 6071229, 12: 6853716, 14: 3755920, 16: 705041}; last line: PASS.
Corrupted copy A (last word replaced by a one-swap neighbour of word 1, so distance 2): own checker -> `n=28 w=8 M=6360 bad=0 dup=0 mindist=2 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh on the corrupted object -> FAIL.
Corrupted copy B (last word replaced by a duplicate of word 2): own checker -> `n=28 w=8 M=6360 bad=0 dup=1 mindist=0 need>=6 INVALID`; package check_cw.py -> FAIL; run_checks.sh -> FAIL.
(run_checks.sh also printed "planted bug 'pair at distance 2': rejected" among its built-in planted-bug tests.)

## 3. Lineage
Start code claimed: 6359 words, the table's record code (label Car): https://aeb.win.tue.nl/codes/cwc/d6/a28.6.8.6359H
Source type: Brouwer hosted file (plain curl). Fetched copy checked with my checker: `n=28 w=8 M=6359 bad=0 dup=0 mindist=6 need>=6 VALID`.
Shared words recomputed (set intersection of object words with start-code words, bit i = coordinate i): 6171 of 6360; claimed in README and COMMANDS.md: 6171. Match.

## 4. Method smoke test and log
Smoke test (once, in a scratch folder outside the package, not per package): built hunt.c and vfy.c with `cc -O3 -march=native` (no errors). `./hunt 26 6 8 start.txt out.txt 30 1` from the Brouwer 3603 code printed `space 1562275, 4428 neighbours per word, start 3603, after fill 3603` and `start 3603 best 3603 iters 731072`; no out.txt written (documented: written only on growth). `./vfy 26 6 8` accepted the 3603 start code and the 3604 object of the A(26,6,8) package. A second 60 s run on A(26,6,13) from its 16254 start grew to 16266, wrote out.txt, and my checker accepted it (`n=26 w=13 M=16266 ... mindist=6 VALID`).
Log progress-28-6-8.log: 4 slices, 664 s in total, size chain 6359 -> 6360, each slice starts at the previous slice's end. COMMANDS.md claims 4 slices, 664 s, chain 6359 -> 6360. Consistent; last size 6360 = M 6360 (yes).

## 5. Problems found
- Table lower bound 6359 for this cell was re-checked against a fresh fetch of https://aeb.win.tue.nl/codes/Andw.html (page sha256 828a85820d3c189f3ee2bf498342bbb10e1746cc04a1e4331ba56fb33cac7596, identical to the RECORD.md hash): matches.

pass: true
