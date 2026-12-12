# REPRODUCE verdict: constant-weight-codes, cell A(37,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T09:24:06Z

## 1. Own check (written before reading verify-it-yourself/)
I wrote a checker from the definition in C (uint64_t words, `__builtin_popcountll`, `cc -O3`): lines starting with `#` skipped; every other line must be a 0/1 string of exactly 37 characters (character i = coordinate i), weight exactly 5, all words distinct (sorted-compare), and all M(M-1)/2 pairs checked for Hamming distance >= 4.
Output on the object: `n=37 d=4 w=5 M=12518 dups=0 bad=0 mindist=4 => VALID`. Count M = 12518 matches the title and the file name; minimum distance found is 4.
sha256 of the object: c04a86e4df406721b40a1fae3d1b8a9724422962521a049ee456f7231e16b7a7; it matches the 8-hex prefix in README and the full value in INDEX.csv.
Cell facts: INDEX.csv gives value 12518, table_value 12516; the public page (fetched by me) lists the cell in the section "Bounds on A(n,4,5)" with value 12516 (code https://aeb.win.tue.nl/codes/cwc/d4/a37.4.5.12516H); Johnson bound 13186 (recomputed by me: floor(37/5*floor(36/4*floor(35/3*17))) = 13186; the page prints no upper bound in this list).

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temporary copy (run at background priority): sha256 line matched, `words: 12518, distinct: 12518`, `pairs: 78343903, distance histogram: {4: 950228, 6: 8871087, 8: 32354890, 10: 36167698}`, route 1 minimum distance 4, route 2: 62590 subsets of size 4, 0 clashes, `OK: A(37,4,5) >= 12518`, three planted bugs rejected, last line `PASS`; elapsed 234 s. No __pycache__ folder appeared in the copy.
Corrupted copies of the object: (a) one word replaced by a word at distance 2 from word 0 (one 1 and one 0 swapped); (b) one word replaced by a duplicate of word 0. check_cw.py: (a) FAIL (route 1 and route 2 errors, exit 1); (b) FAIL (`1 duplicate words`, exit 1). My own checker: (a) INVALID, minimum distance 2; (b) INVALID, 1 duplicate, minimum distance 0.

## 3. Lineage
Start code: one plain curl of https://aeb.win.tue.nl/codes/cwc/d4/a37.4.5.12516H: line `$BASE=16` then 12516 hex words, all distinct, all of weight 5, below 2^37; converted to 0/1 and run through my checker: `M=12516 ... mindist=4 => VALID`. So it is a valid code of the stated size 12516.
Shared words with the claimed object (bit i = coordinate i on both sides): 12203; README and how-we-built-it/COMMANDS.md claim 12203. Equal.

## 4. Method smoke test and log
Compiled this package's how-we-built-it/hunt3.c (`cc -O3 -march=native`, no warnings shown) and ran `./hunt3 37 4 5 start.txt out.txt 30 1` from the start code written as hex words (one per line, no header). Printed: `space 435897, 160 neighbours per word, start 12516, after fill 12516, profile 0, cache on` and `start 12516 best 12516 iters 217472`. It ran without error and did not grow the code in 30 seconds, so no out.txt was written (the program writes only on growth; COMMANDS.md says so). Validity of a grown code could therefore not be tested by an output file; the load of the start code and the reported counts agree with the 12516 words of the start code.
Log (how-we-built-it/logs): I parsed every slice line. 12 slices, 3611 seconds in total, size chain 12516 -> 12518, every gain equals after minus before; this equals the figures in COMMANDS.md ("12 slices ... 3611 seconds in total; sizes 12516 -> 12518"). The last size in the log equals the object size 12518.

## 5. Problems found
None of substance. Minor: slice durations in the log are 300 to 328 seconds while the text says slices of 300 seconds (wall-clock stop plus load). README run-time statements (about 200 s for run_checks.sh) are close to what I saw (234 s).

pass: true
