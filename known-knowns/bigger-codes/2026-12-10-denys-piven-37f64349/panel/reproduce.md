# REPRODUCE verdict: constant-weight-codes, cell A(49,6,6)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T09:27:41Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker: C, uint64_t words, __builtin_popcountll, cc -O3, written from the definition. n=49, d=6, w=6 taken from the README title; format of the object: 0/1 string of n characters.
- words counted: 10135 (README title: 10135)
- malformed lines / wrong weight / out-of-range or non-increasing positions: 0
- duplicate words: 0
- pairs tested: 51354045 (all pairs, no sampling)
- minimum pairwise Hamming distance: 6 (required >= 6)
- own checker verdict: VALID (0.06 s wall, background priority)
- sha256 of object: 37f64349a14cff723a12d0b97c808898b61c9b9ca7f7b5f3d3506c5826a10c23
- equals the 8-hex prefix in README and the full value in INDEX.csv: yes

## 2. Package checker and corrupted copy
Package copied to a temp folder (without panel/), `sh verify-it-yourself/run_checks.sh` run there (109.42 s wall, background priority). Output:
```
sha256 37f64349a14cff723a12d0b97c808898b61c9b9ca7f7b5f3d3506c5826a10c23
words: 10135, distinct: 10135
pairs: 51354045, distance histogram: {6: 1036182, 8: 6698852, 10: 21298788, 12: 22320223}
route 1 minimum distance: 6
route 2: 152025 subsets of size 4, 0 clashes
OK: A(49,6,6) >= 10135
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
Last line: PASS.
Exhaustiveness of check_cw.py for this code: all-pairs route (51354045 pairs <= 2*10^8): popcount of XOR for every pair, histogram printed.

Corrupted copies (made from the object by a small script):
- word 2 replaced by a neighbour of word 1 at distance 2: own checker: `words=10135 bad_format_or_weight=0 duplicates=0 mindist=2 required_d=6 pairs=51354045` -> INVALID; check_cw.py: `error: route 1: 8 pairs at distance < 6; error: route 2: 12 (t+1)-subsets occur in two words; FAIL`.
- word 2 replaced by a copy of word 1: own checker: `words=10135 bad_format_or_weight=0 duplicates=1 mindist=0 required_d=6 pairs=51354045` -> INVALID; check_cw.py: `error: 1 duplicate words; error: route 1: 1 pairs at distance < 6; FAIL`.
- run_checks.sh run with the distance-2 corrupted object in place of the object: `sha256 differs from 37f64349a14cff723a12d0b97c808898b61c9b9ca7f7b5f3d3506c5826a10c23; FAIL`.
Both corrupted objects rejected by my checker and by check_cw.py; run_checks.sh also rejects (at the sha256 step).

## 3. Lineage
Start code named in README and how-we-built-it/COMMANDS.md: https://aeb.win.tue.nl/codes/cwc/d6/a49.6.6.10134H (one plain curl; `$BASE=16` header, hex words, bit i = coordinate i).
- start code as downloaded: 10134 words, weight 6 each, 0 duplicates, min distance 6 over all pairs (required >= 6): valid code of the stated size.
- words shared with the object (own computation, sorted-set intersection of normalised masks): 9852
- shared count claimed in README/COMMANDS.md: 9852
- match: yes

## 4. Method smoke test and log
Log how-we-built-it/logs/progress-49-6-6.log: 3 slices, 961 s in total; size chain from the log: 10134 -> 10134 -> 10134 -> 10135. Chain stated in README/COMMANDS.md: 10134 -> 10135. Each slice starts at the previous slice's end size, every gain equals after - before, sizes never decrease, last size = 10135 = M (10135).
Total seconds per COMMANDS.md: 961.
Smoke test (done once, not per package, on the A(36,8,7) package's hunt3.c): built and run for 30 s from the A(36,8,7) start code, 768 -> 770 words, output code valid (min distance 8, all pairs). Details in that package's verdict. This package's hunt3.c was not rebuilt separately.

## 5. Problems found
- 2 of 3 logged slices gained nothing (the size chain is flat there); the claim does not depend on them.
- In the corrupted-copy test run_checks.sh stops at the sha256 comparison before the distance checks, so the corrupted copy was also run through check_cw.py directly; both layers reject.
- Nothing material: object valid, sha256 matches, checker passes and rejects corruptions, shared-word count matches.

pass: true
