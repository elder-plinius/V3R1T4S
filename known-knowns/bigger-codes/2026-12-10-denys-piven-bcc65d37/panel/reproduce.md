# REPRODUCE verdict: constant-weight-codes, cell A(40,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T09:27:41Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker: C, uint64_t words, __builtin_popcountll, cc -O3, written from the definition. n=40, d=4, w=5 taken from the README title; format of the object: 0/1 string of n characters.
- words counted: 17504 (README title: 17504)
- malformed lines / wrong weight / out-of-range or non-increasing positions: 0
- duplicate words: 0
- pairs tested: 153186256 (all pairs, no sampling)
- minimum pairwise Hamming distance: 4 (required >= 4)
- own checker verdict: VALID (0.19 s wall, background priority)
- sha256 of object: bcc65d37103ba87d834f6ef818435dffb9a298eccbfafd751fc37c6fd4738454
- equals the 8-hex prefix in README and the full value in INDEX.csv: yes

## 2. Package checker and corrupted copy
Package copied to a temp folder (without panel/), `sh verify-it-yourself/run_checks.sh` run there (327.10 s wall, background priority). Output:
```
sha256 bcc65d37103ba87d834f6ef818435dffb9a298eccbfafd751fc37c6fd4738454
words: 17504, distinct: 17504
pairs: 153186256, distance histogram: {4: 1466291, 6: 15167159, 8: 60990739, 10: 75562067}
route 1 minimum distance: 4
route 2: 87520 subsets of size 4, 0 clashes
OK: A(40,4,5) >= 17504
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
Last line: PASS.
Exhaustiveness of check_cw.py for this code: all-pairs route (153186256 pairs <= 2*10^8): popcount of XOR for every pair, histogram printed.

Corrupted copies (made from the object by a small script):
- word 2 replaced by a neighbour of word 1 at distance 2: own checker: `words=17504 bad_format_or_weight=0 duplicates=0 mindist=2 required_d=4 pairs=153186256` -> INVALID; check_cw.py: `error: route 1: 3 pairs at distance < 4; error: route 2: 3 (t+1)-subsets occur in two words; FAIL`.
- word 2 replaced by a copy of word 1: own checker: `words=17504 bad_format_or_weight=0 duplicates=1 mindist=0 required_d=4 pairs=153186256` -> INVALID; check_cw.py: `error: 1 duplicate words; error: route 1: 1 pairs at distance < 4; FAIL`.
- run_checks.sh run with the distance-2 corrupted object in place of the object: `sha256 differs from bcc65d37103ba87d834f6ef818435dffb9a298eccbfafd751fc37c6fd4738454; FAIL`.
Both corrupted objects rejected by my checker and by check_cw.py; run_checks.sh also rejects (at the sha256 step).

## 3. Lineage
Start code named in README and how-we-built-it/COMMANDS.md: https://aeb.win.tue.nl/codes/cwc/d4/a40.4.5.17495H (one plain curl; `$BASE=16` header, hex words, bit i = coordinate i).
- start code as downloaded: 17495 words, weight 5 each, 0 duplicates, min distance 4 over all pairs (required >= 4): valid code of the stated size.
- words shared with the object (own computation, sorted-set intersection of normalised masks): 17064
- shared count claimed in README/COMMANDS.md: 17064
- match: yes

Intermediate code named in README (github 9c8638a, a40.4.5.17500.txt, hex words, fetched with one curl): 17500 words, all weight 5, 0 duplicates, min distance 4 over all pairs, so it is a valid code of the stated size. It shares 17096 words with the table's start code and 17211 words with the object, i.e. the 17495 -> 17500 -> 17504 chain is plausible. The step 17495 -> 17500 is not in the log; COMMANDS.md says so explicitly.

## 4. Method smoke test and log
Log how-we-built-it/logs/progress-40-4-5.log: 4 slices, 1207 s in total; size chain from the log: 17500 -> 17501 -> 17503 -> 17504 -> 17504. Chain stated in README/COMMANDS.md: 17495 -> 17500 -> 17501 -> 17503 -> 17504. Each slice starts at the previous slice's end size, every gain equals after - before, sizes never decrease, last size = 17504 = M (17504).
Total seconds per COMMANDS.md: 1207.
Smoke test (done once, not per package, on the A(36,8,7) package's hunt3.c): built and run for 30 s from the A(36,8,7) start code, 768 -> 770 words, output code valid (min distance 8, all pairs). Details in that package's verdict. This package's hunt3.c was not rebuilt separately.

## 5. Problems found
- The log covers only 17500 -> 17504; the first step 17495 -> 17500 is documented in COMMANDS.md as an earlier one-minute test run and is backed by the verified 17500-word intermediate code (not by a log line). Minor, disclosed.
- 1 of 4 logged slices gained nothing (the size chain is flat there); the claim does not depend on them.
- In the corrupted-copy test run_checks.sh stops at the sha256 comparison before the distance checks, so the corrupted copy was also run through check_cw.py directly; both layers reject.
- Nothing material: object valid, sha256 matches, checker passes and rejects corruptions, shared-word count matches.

pass: true
