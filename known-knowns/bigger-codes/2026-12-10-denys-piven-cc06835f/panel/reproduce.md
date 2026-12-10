# REPRODUCE verdict: constant-weight-codes, cell A(45,8,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T21:58:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (uint64_t words, __builtin_popcountll, cc -O3), written from the definition: skips the `#` description line, requires every word to have length 45 over {0,1}, weight exactly 8, all words distinct (sorted comparison), and compares all pairs for Hamming distance >= 8.
Result: M=8271, bad lines 0, duplicates 0, minimum distance 8, pairs below 8: 0 -> VALID.
sha256 of the object (own computation): cc06835f24bcaa77dcf1ae0f404550f7287cb1a6eae31e76d8fb5ffcd2bf7396. It matches the 8-hex prefix in README and the full value in INDEX.csv.

## 2. Package checker and corrupted copy
Package copied to a temp folder; `sh verify-it-yourself/run_checks.sh` (taskpolicy -b) printed: 8271 words, 34200585 pairs, histogram {8: 1002991, 10: 3510277, 12: 10628137, 14: 12826094, 16: 6233086}, route 1 minimum distance 8, route 2 463176 subsets of size 5 with 0 clashes, OK A(45,8,8) >= 8271, three planted bugs rejected, last line PASS. Wall time 1m32s. No __pycache__ folder in the copy.
Corrupted copies: (a) last word replaced by word 0 with one 1 moved (distance 2 from word 0); (b) last word replaced by a duplicate of word 0. Own checker: (a) INVALID, minimum distance 2, 8 violating pairs; (b) INVALID, 1 duplicate. check_cw.py: (a) "route 2: 28 (t+1)-subsets occur in two words", FAIL, exit 1; (b) "route 1: 1 pairs at distance < 8", FAIL, exit 1.

## 3. Lineage
Downloaded https://aeb.win.tue.nl/codes/cwc/d8/a46.8.8.10002H with one plain curl: `$BASE=16` line plus 10002 hex words (sha256 9d08089a788be4839fbf4fb5dd51415c2891e203b0251a1a9730bc5d8e6b4d96, equal to the hash stated in COMMANDS.md). Own parse: 10002 words, all weight 8; own checker on them as length-46 words: VALID, minimum distance 8. The page Andw.html lists it as 10002 (label Hu) for A(46,8,8) and 8258 (label Hu) for A(45,8,8).
Own shortening code (not the package script): ones per coordinate counted over the 46 coordinates; the minimum is 1731, reached only at coordinate 31; keeping the 8271 words with a zero there and deleting the coordinate gives a word set equal to the object's word set (set comparison True). Claimed: coordinate 31, 1731 ones, 8271 words. Match. There is no shared-word-with-search count in this package.

## 4. Method smoke test and log
No search in this package, so no hunt3 test and no log (as stated). Instead, in a temp copy: `python3 -B how-we-built-it/shorten.py start.txt 46 out.txt` on the downloaded file printed "coordinate 31 has 1731 ones; 8271 of 10002 words kept"; sha256 of out.txt = cc06835f24bcaa77dcf1ae0f404550f7287cb1a6eae31e76d8fb5ffcd2bf7396, identical to the object (cmp also reports identical bytes). No __pycache__ created.

## 5. Problems found
None. The result depends on the hosted file staying unchanged, as the package itself states.

pass: true
