# REPRODUCE verdict: constant-weight-codes, cell A(31,8,6)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T21:58:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (uint64_t words, __builtin_popcountll, cc -O3), written from the definition: skips the `#` description line, requires every word to have length 31 over {0,1}, weight exactly 6, all words distinct (sorted comparison), and compares all pairs for Hamming distance >= 8.
Result: M=165, bad lines 0, duplicates 0, minimum distance 8, pairs below 8: 0 -> VALID.
sha256 of the object (own computation): 0de2938f95fc4099f83c771b7ef78963af5df1f7877f27cb01fd68264ae5d9af. It matches the 8-hex prefix in README and the full value in INDEX.csv.

## 2. Package checker and corrupted copy
Package copied to a temp folder; `sh verify-it-yourself/run_checks.sh` (taskpolicy -b) printed: 165 words, 13530 pairs, histogram {8: 5526, 10: 4304, 12: 3700}, route 1 minimum distance 8, route 2 3300 subsets of size 3 with 0 clashes, OK A(31,8,6) >= 165, three planted bugs rejected, last line PASS (1.7 s). No __pycache__ folder in the copy.
Corrupted copies: (a) last word replaced by word 0 with one 1 moved (distance 2 from word 0); (b) last word replaced by a duplicate of word 0. Own checker: (a) INVALID, minimum distance 2, 10 violating pairs; (b) INVALID, 1 duplicate. check_cw.py: (a) "route 2: 19 (t+1)-subsets occur in two words", FAIL, exit 1; (b) "route 1: 1 pairs at distance < 8", FAIL, exit 1.

## 3. Lineage
Downloaded https://aeb.win.tue.nl/codes/cwc/d8/a31.8.6.161 with one plain curl: 161 lines of 31 characters 0/1 (sha256 b279a1cbc25f419adff93697e33228eb3ed1b7cb238ac309b8c18aabc2255688). Own parse: 161 distinct words, all weight 6; own checker: VALID, minimum distance 8. The page Andw.html lists this file as 161 (label Šim) with upper bound 217.
Shared words between the start code and the object (own count, set intersection): 122. Claimed in README and COMMANDS.md: 122. Match.

## 4. Method smoke test and log
hunt3.c of this package built with `cc -O3 -march=native`; `./hunt3 31 8 6 start.txt out.txt 30 1` (taskpolicy -b) from the 161 words written as hex. Output: "space 736281, 50650 neighbours per word, start 161, after fill 161 ...", best 162 at 2 s, 163 and 164 at 7 s, 165 at 8 s, final "start 161 best 165 iters 3904". out.txt (hex words) converted to 0/1 and checked with my own checker: 165 words, VALID, minimum distance 8.
Log logs/progress-31-8-6.log: 2 slices, 301 s each = 602 s, matching COMMANDS.md; 161 -> 165 (gain +4) in the first, 165 -> 165 in the second. Consistent with the size chain 161 -> 165 in README.

## 5. Problems found
None material. Not reproducible byte for byte by design (wall-clock stop); the smoke test nevertheless reached 165 within 8 s.

pass: true
