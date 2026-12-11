# REPRODUCE verdict: constant-weight-codes, cell A(49,6,6)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T09:24:06Z

## 1. Own check (written before reading verify-it-yourself/)
I wrote a checker from the definition in C (uint64_t words, `__builtin_popcountll`, `cc -O3`): lines starting with `#` skipped; every other line must be a 0/1 string of exactly 49 characters (character i = coordinate i), weight exactly 6, all words distinct (sorted-compare), and all M(M-1)/2 pairs checked for Hamming distance >= 6.
Output on the object: `n=49 d=6 w=6 M=10137 dups=0 bad=0 mindist=6 => VALID`. Count M = 10137 matches the title and the file name; minimum distance found is 6.
sha256 of the object: 9316ad6329cbfc9877ebec6a8a89d8326574d82730dca5d146d052da691b655f; it matches the 8-hex prefix in README and the full value in INDEX.csv.
Cell facts: INDEX.csv gives value 10137, table_value 10135; the public page (fetched by me) lists the cell in the section "Values of A(n,6,6)" with value 10135 (code https://aeb.win.tue.nl/codes/cwc/d6/a49.6.6.10135H); upper bound 13793 (the page prints 10135-13793).

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temporary copy (run at background priority): sha256 line matched, `words: 10137, distinct: 10137`, `pairs: 51374316, distance histogram: {6: 1036555, 8: 6701470, 10: 21307072, 12: 22329219}`, route 1 minimum distance 6, route 2: 152055 subsets of size 4, 0 clashes, `OK: A(49,6,6) >= 10137`, three planted bugs rejected, last line `PASS`; elapsed 143 s. No __pycache__ folder appeared in the copy.
Corrupted copies of the object: (a) one word replaced by a word at distance 2 from word 0 (one 1 and one 0 swapped); (b) one word replaced by a duplicate of word 0. check_cw.py: (a) FAIL (route 1 and route 2 errors, exit 1); (b) FAIL (`1 duplicate words`, exit 1). My own checker: (a) INVALID, minimum distance 2; (b) INVALID, 1 duplicate, minimum distance 0.

## 3. Lineage
Start code: one plain curl of https://aeb.win.tue.nl/codes/cwc/d6/a49.6.6.10135H: line `$BASE=16` then 10135 hex words, all distinct, all of weight 6, below 2^49; converted to 0/1 and run through my checker: `M=10135 ... mindist=6 => VALID`. So it is a valid code of the stated size 10135.
Shared words with the claimed object (bit i = coordinate i on both sides): 9838; README and how-we-built-it/COMMANDS.md claim 9838. Equal.

## 4. Method smoke test and log
Compiled this package's how-we-built-it/hunt3.c (`cc -O3 -march=native`, no warnings shown) and ran `./hunt3 49 6 6 start.txt out.txt 30 1` from the start code written as hex words (one per line, no header). Printed: `space 13983816, 13803 neighbours per word, start 10135, after fill 10135, profile 0, cache off` and `start 10135 best 10135 iters 2816`. It ran without error and did not grow the code in 30 seconds, so no out.txt was written (the program writes only on growth; COMMANDS.md says so). Validity of a grown code could therefore not be tested by an output file; the load of the start code and the reported counts agree with the 10135 words of the start code.
Log (how-we-built-it/logs): I parsed every slice line. 11 slices, 3595 seconds in total, size chain 10135 -> 10136 -> 10137, every gain equals after minus before; this equals the figures in COMMANDS.md ("11 slices ... 3595 seconds in total; sizes 10135 -> 10136 -> 10137"). The last size in the log equals the object size 10137.

## 5. Problems found
None of substance. Minor: slice durations in the log are 300 to 328 seconds while the text says slices of 300 seconds (wall-clock stop plus load). README run-time statements (about 130 s for run_checks.sh) are close to what I saw (143 s).

pass: true
