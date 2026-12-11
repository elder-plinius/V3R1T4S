# REPRODUCE verdict: constant-weight-codes, cell A(36,8,7)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T09:27:41Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker: C, uint64_t words, __builtin_popcountll, cc -O3, written from the definition. n=36, d=8, w=7 taken from the README title; format of the object: 0/1 string of n characters.
- words counted: 775 (README title: 775)
- malformed lines / wrong weight / out-of-range or non-increasing positions: 0
- duplicate words: 0
- pairs tested: 299925 (all pairs, no sampling)
- minimum pairwise Hamming distance: 8 (required >= 8)
- own checker verdict: VALID (0.49 s wall, background priority)
- sha256 of object: 57e1a759a242f5c53d9ec050dcbd0def4bd78ed043ddc0883dc58756d67dc3ea
- equals the 8-hex prefix in README and the full value in INDEX.csv: yes

## 2. Package checker and corrupted copy
Package copied to a temp folder (without panel/), `sh verify-it-yourself/run_checks.sh` run there (2.24 s wall, background priority). Output:
```
sha256 57e1a759a242f5c53d9ec050dcbd0def4bd78ed043ddc0883dc58756d67dc3ea
words: 775, distinct: 775
pairs: 299925, distance histogram: {8: 44296, 10: 78363, 12: 124415, 14: 52851}
route 1 minimum distance: 8
route 2: 27125 subsets of size 4, 0 clashes
OK: A(36,8,7) >= 775
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
Last line: PASS.
Exhaustiveness of check_cw.py for this code: all-pairs route (299925 pairs <= 2*10^8): popcount of XOR for every pair, histogram printed.

Corrupted copies (made from the object by a small script):
- word 2 replaced by a neighbour of word 1 at distance 2: own checker: `words=775 bad_format_or_weight=0 duplicates=0 mindist=2 required_d=8 pairs=299925` -> INVALID; check_cw.py: `error: route 1: 1 pairs at distance < 8; error: route 2: 15 (t+1)-subsets occur in two words; FAIL`.
- word 2 replaced by a copy of word 1: own checker: `words=775 bad_format_or_weight=0 duplicates=1 mindist=0 required_d=8 pairs=299925` -> INVALID; check_cw.py: `error: 1 duplicate words; error: route 1: 1 pairs at distance < 8; FAIL`.
- run_checks.sh run with the distance-2 corrupted object in place of the object: `sha256 differs from 57e1a759a242f5c53d9ec050dcbd0def4bd78ed043ddc0883dc58756d67dc3ea; FAIL`.
Both corrupted objects rejected by my checker and by check_cw.py; run_checks.sh also rejects (at the sha256 step).

## 3. Lineage
Start code named in README and how-we-built-it/COMMANDS.md: https://aeb.win.tue.nl/codes/cwc/d8/a36.8.7.768H (one plain curl; `$BASE=16` header, hex words, bit i = coordinate i).
- start code as downloaded: 768 words, weight 7 each, 0 duplicates, min distance 8 over all pairs (required >= 8): valid code of the stated size.
- words shared with the object (own computation, sorted-set intersection of normalised masks): 732
- shared count claimed in README/COMMANDS.md: 732
- match: yes

## 4. Method smoke test and log
Log how-we-built-it/logs/progress-36-8-7.log: 3 slices, 958 s in total; size chain from the log: 768 -> 775 -> 775 -> 775. Chain stated in README/COMMANDS.md: 768 -> 775. Each slice starts at the previous slice's end size, every gain equals after - before, sizes never decrease, last size = 775 = M (775).
Total seconds per COMMANDS.md: 958.
Smoke test (done once, on this package's A(36,8,7) tool):
hunt3.c from this package built with `cc -O3 -march=native -o hunt3 hunt3.c` (no warnings printed); run `./hunt3 36 8 7 start.txt out.txt 30 1` at background priority from the 768-word start code (hex words, `$BASE=16` line removed). It printed:
```
space 8347680, 136619 neighbours per word, start 768, after fill 768, profile 0, cache off
it 83 best 769 (11 s)
it 155 best 770 (17 s)
start 768 best 770 iters 320
```
out.txt written (770 words, hex). Own checker on out.txt (all 296065 pairs): 770 words, weight 7, 0 duplicates, min distance 8: VALID; it shares 731 words with the start code. So the tool runs, grows the code (768 -> 770 in 30 s) and writes a valid code.

## 5. Problems found
- 2 of 3 logged slices gained nothing (the size chain is flat there); the claim does not depend on them.
- In the corrupted-copy test run_checks.sh stops at the sha256 comparison before the distance checks, so the corrupted copy was also run through check_cw.py directly; both layers reject.
- Nothing material: object valid, sha256 matches, checker passes and rejects corruptions, shared-word count matches.

pass: true
