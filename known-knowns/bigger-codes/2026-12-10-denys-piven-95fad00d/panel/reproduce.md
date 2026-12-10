# REPRODUCE verdict: constant-weight-codes, cell A(63,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim packages and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T09:27:41Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker: C, uint64_t words, __builtin_popcountll, cc -O3, written from the definition. n=63, d=4, w=5 taken from the README title; format of the object: positions (w characters, increasing, 0-9A-Za-z+/).
- words counted: 115336 (README title: 115336)
- malformed lines / wrong weight / out-of-range or non-increasing positions: 0
- duplicate words: 0
- pairs tested: 6651138780 (all pairs, no sampling)
- minimum pairwise Hamming distance: 4 (required >= 4)
- own checker verdict: VALID (8.42 s wall, background priority)
- sha256 of object: 95fad00d05dff7f8835ca74440e214564bfb234d27b554135010069d8759436a
- equals the 8-hex prefix in README and the full value in INDEX.csv: yes

## 2. Package checker and corrupted copy
Package copied to a temp folder (without panel/), `sh verify-it-yourself/run_checks.sh` run there (195.09 s wall, background priority). Output:
```
words: 115336, distinct: 115336
pairs: 6651138780 (more than 200000000, so route 1 uses neighbourhoods)
route 1: 33447440 lookups of weight-5 words at distance 2..2 from a word, 0 hits
route 1 minimum distance: >= 4
route 2: 576680 subsets of size 4, 0 clashes
OK: A(63,4,5) >= 115336
planted bug 'pair at distance 2': rejected
planted bug 'word of wrong weight': rejected
planted bug 'duplicated word': rejected
PLANTED_BUGS: PASS
PASS
```
Last line: PASS.
Exhaustiveness of check_cw.py for this code: neighbourhood route (M*(M-1)/2 = 6651138780 pairs > 2*10^8): for each word every weight-5 word at distance 2 is looked up in the set. Two distinct weight-5 words are always at even distance, so distance < 4 means exactly distance 2, and every such pair is hit by the lookup from either word; I judge this route exhaustive for d=4 (and the sets of ones are also checked by route 2, no 4-subset of positions in two words). It is equivalent to all pairs, not a sample.

Corrupted copies (made from the object by a small script):
- word 2 replaced by a neighbour of word 1 at distance 2: own checker: `words=115336 bad_format_or_weight=0 duplicates=0 mindist=2 required_d=4 pairs=6651138780` -> INVALID; check_cw.py: `error: route 1: 8 ordered pairs at distance < 4; error: route 2: 4 (t+1)-subsets occur in two words; FAIL`.
- word 2 replaced by a copy of word 1: own checker: `words=115336 bad_format_or_weight=0 duplicates=1 mindist=0 required_d=4 pairs=6651138780` -> INVALID; check_cw.py: `route 2: 576675 subsets of size 4, 0 clashes; error: 1 duplicate words; FAIL`.
- run_checks.sh run with the distance-2 corrupted object in place of the object: `sha256 differs from 95fad00d05dff7f8835ca74440e214564bfb234d27b554135010069d8759436a; FAIL`.
Both corrupted objects rejected by my checker and by check_cw.py; run_checks.sh also rejects (at the sha256 step).

## 3. Lineage
Start code named in README and how-we-built-it/COMMANDS.md: https://aeb.win.tue.nl/codes/cwc/d4/a63.4.5.115322H (one plain curl; `$BASE=16` header, hex words, bit i = coordinate i).
- start code as downloaded: 115322 words, weight 5 each, 0 duplicates, min distance 4 over all pairs (required >= 4): valid code of the stated size.
- words shared with the object (own computation, sorted-set intersection of normalised masks): 114353
- shared count claimed in README/COMMANDS.md: 114353
- match: yes

## 4. Method smoke test and log
Log how-we-built-it/logs/progress-63-4-5.log: 4 slices, 1372 s in total; size chain from the log: 115322 -> 115323 -> 115326 -> 115330 -> 115336. Chain stated in README/COMMANDS.md: 115322 -> 115323 -> 115326 -> 115330 -> 115336. Each slice starts at the previous slice's end size, every gain equals after - before, sizes never decrease, last size = 115336 = M (115336).
Total seconds per COMMANDS.md: 1372.
Smoke test (done once, not per package, on the A(36,8,7) package's hunt3.c): built and run for 30 s from the A(36,8,7) start code, 768 -> 770 words, output code valid (min distance 8, all pairs). Details in that package's verdict. This package's hunt3.c was not rebuilt separately.

## 5. Problems found
- Package check_cw.py does not test all pairs for this code (neighbourhood route); judged exhaustive for d=4, and my independent all-pairs C check agrees (min distance 4).
- In the corrupted-copy test run_checks.sh stops at the sha256 comparison before the distance checks, so the corrupted copy was also run through check_cw.py directly; both layers reject.
- Nothing material: object valid, sha256 matches, checker passes and rejects corruptions, shared-word count matches.

pass: true
