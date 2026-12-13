# REPRODUCE verdict: constant-weight-codes, cell A(30,6,6)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T09:24:06Z

## 1. Own check (written before reading verify-it-yourself/)
I wrote a checker from the definition in C (uint64_t words, `__builtin_popcountll`, `cc -O3`): lines starting with `#` skipped; every other line must be a 0/1 string of exactly 30 characters (character i = coordinate i), weight exactly 6, all words distinct (sorted-compare), and all M(M-1)/2 pairs checked for Hamming distance >= 6.
Output on the object: `n=30 d=6 w=6 M=1321 dups=0 bad=0 mindist=6 => VALID`. Count M = 1321 matches the title and the file name; minimum distance found is 6.
sha256 of the object: a0c5fa6db1b9e16876fec3dc03b7ecbf6a532c93f38daaa7b0a14f4cbf615e05; it matches the 8-hex prefix in README and the full value in INDEX.csv.
Cell facts: INDEX.csv gives value 1321, table_value 1319; the public page (fetched by me) lists the cell in the section "Values of A(n,6,6)" with value 1319 (code https://aeb.win.tue.nl/codes/cwc/d6/a30.6.6.1319H); upper bound 1820 (the page prints 1319-1820).

## 2. Package checker and corrupted copy
`sh verify-it-yourself/run_checks.sh` in a temporary copy (run at background priority): sha256 line matched, `words: 1321, distinct: 1321`, `pairs: 871860, distance histogram: {6: 78635, 8: 218572, 10: 382102, 12: 192551}`, route 1 minimum distance 6, route 2: 19815 subsets of size 4, 0 clashes, `OK: A(30,6,6) >= 1321`, three planted bugs rejected, last line `PASS`; elapsed 4 s. No __pycache__ folder appeared in the copy.
Corrupted copies of the object: (a) one word replaced by a word at distance 2 from word 0 (one 1 and one 0 swapped); (b) one word replaced by a duplicate of word 0. check_cw.py: (a) FAIL (route 1 and route 2 errors, exit 1); (b) FAIL (`1 duplicate words`, exit 1). My own checker: (a) INVALID, minimum distance 2; (b) INVALID, 1 duplicate, minimum distance 0.

## 3. Lineage
Start code: one plain curl of https://aeb.win.tue.nl/codes/cwc/d6/a30.6.6.1319H: line `$BASE=16` then 1319 hex words, all distinct, all of weight 6, below 2^30; converted to 0/1 and run through my checker: `M=1319 ... mindist=6 => VALID`. So it is a valid code of the stated size 1319.
Shared words with the claimed object (bit i = coordinate i on both sides): 1181; README and how-we-built-it/COMMANDS.md claim 1181. Equal.

## 4. Method smoke test and log
Compiled this package's how-we-built-it/hunt3.c (`cc -O3 -march=native`, no warnings shown) and ran `./hunt3 30 6 6 start.txt out.txt 30 1` from the start code written as hex words (one per line, no header). Printed: `space 593775, 4284 neighbours per word, start 1319, after fill 1319, profile 0, cache off` and `start 1319 best 1319 iters 36352`. It ran without error and did not grow the code in 30 seconds, so no out.txt was written (the program writes only on growth; COMMANDS.md says so). Validity of a grown code could therefore not be tested by an output file; the load of the start code and the reported counts agree with the 1319 words of the start code.
Log (how-we-built-it/logs): I parsed every slice line. 8 slices, 2408 seconds in total, size chain 1319 -> 1321, every gain equals after minus before; this equals the figures in COMMANDS.md ("8 slices ... 2408 seconds in total; sizes 1319 -> 1321"). The last size in the log equals the object size 1321.

## 5. Problems found
None of substance.

pass: true
