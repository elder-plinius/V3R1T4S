# REPRODUCE verdict: constant-weight-codes, cell A(31,8,8)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T09:24:06Z

## 1. Own check (written before reading verify-it-yourself/)
I wrote a checker from the definition in C (uint64_t words, `__builtin_popcountll`, `cc -O3`): lines starting with `#` skipped; every other line must be a 0/1 string of exactly 31 characters (character i = coordinate i), weight exactly 8, all words distinct (sorted-compare), and all M(M-1)/2 pairs checked for Hamming distance >= 8.
Output on the object: `n=31 d=8 w=8 M=1374 dups=0 bad=0 mindist=8 => VALID`. Count M = 1374 matches the title and the file name; minimum distance found is 8.
sha256 of the object: a1ee798fd6a7f903b181234c2eec94b11ddca4ba785b6c4dea5fba5facdf8baf; it matches the 8-hex prefix in README and the full value in INDEX.csv.
Cell facts: INDEX.csv gives value 1374, table_value 1366; the public page (fetched by me) lists the cell in the section "Lower bounds for A(n,8,8) and kissing numbers" with value 1366 (code https://aeb.win.tue.nl/codes/cwc/d8/a31.8.8.1366H); Johnson bound 2638 (recomputed by me: floor(31/8*floor(30/7*floor(29/6*floor(28/5*6)))) = 2638; the page prints no upper bound in this list).

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temporary copy (run at background priority): sha256 line matched, `words: 1374, distinct: 1374`, `pairs: 943251, distance histogram: {8: 133368, 10: 136623, 12: 410147, 14: 196706, 16: 66407}`, route 1 minimum distance 8, route 2: 76944 subsets of size 5, 0 clashes, `OK: A(31,8,8) >= 1374`, three planted bugs rejected, last line `PASS`; elapsed 5 s. No __pycache__ folder appeared in the copy.
Corrupted copies of the object: (a) one word replaced by a word at distance 2 from word 0 (one 1 and one 0 swapped); (b) one word replaced by a duplicate of word 0. check_cw.py: (a) FAIL (route 1 and route 2 errors, exit 1); (b) FAIL (`1 duplicate words`, exit 1). My own checker: (a) INVALID, minimum distance 2; (b) INVALID, 1 duplicate, minimum distance 0.

## 3. Lineage
Start code: one plain curl of https://aeb.win.tue.nl/codes/cwc/d8/a31.8.8.1366H: line `$BASE=16` then 1366 hex words, all distinct, all of weight 8, below 2^31; converted to 0/1 and run through my checker: `M=1366 ... mindist=8 => VALID`. So it is a valid code of the stated size 1366.
Shared words with the claimed object (bit i = coordinate i on both sides): 0; README and how-we-built-it/COMMANDS.md claim 0. Equal.

Lineage of the first gain (the description in HOW_WE_FOUND_IT.md and COMMANDS.md, `seed short0`): I downloaded the table's A(32,8,8) code (1713 words, https://aeb.win.tue.nl/codes/cwc/d8/a32.8.8.1713H; all distinct, all of weight 8). The coordinate with the fewest ones is coordinate 27 (388 ones); the words with a zero there, with that coordinate deleted, give 1325 words, of which 1059 are words of the claimed object. So the object is clearly related to this shortening (not to the table's 31-code), as described. I did not re-run the 1366 -> 1371 step itself (it depends on the unrecorded random path); the claim of 0 shared words with the start code is exact.

## 4. Method smoke test and log
Compiled this package's how-we-built-it/hunt3.c (`cc -O3 -march=native`, no warnings shown) and ran `./hunt3 31 8 8 start.txt out.txt 30 1` from the start code written as hex words (one per line, no header). Printed: `space 7888725, 106444 neighbours per word, start 1366, after fill 1366, profile 0, cache off` and `start 1366 best 1366 iters 1536`. It ran without error and did not grow the code in 30 seconds, so no out.txt was written (the program writes only on growth; COMMANDS.md says so). Validity of a grown code could therefore not be tested by an output file; the load of the start code and the reported counts agree with the 1366 words of the start code.
Log (how-we-built-it/logs): I parsed every slice line. 10 slices, 3092 seconds in total, size chain 1366 -> 1371 -> 1374, every gain equals after minus before; this equals the figures in COMMANDS.md ("10 slices ... 3092 seconds in total; sizes 1366 -> 1371 -> 1374"). The last size in the log equals the object size 1374.

## 5. Problems found
None of substance.

pass: true
