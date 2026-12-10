# REPRODUCE verdict: constant-weight-codes, cell A(41,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T21:58:34Z

## 1. Own check (written before reading verify-it-yourself/)
Own C checker (uint64_t words, __builtin_popcountll, cc -O3), written from the definition: skips the `#` description line, requires every word to have length 41 over {0,1}, weight exactly 5, all words distinct (sorted comparison), and compares all pairs for Hamming distance >= 4.
Result: M=19568, bad lines 0, duplicates 0, minimum distance 4, pairs below 4: 0 -> VALID.
sha256 of the object (own computation): 9931d773d29ddd9cbf0e22f741c663c49f31572f5948cc0ecc136e0c31879f7e. It matches the 8-hex prefix in README and the full value in INDEX.csv.

## 2. Package checker and corrupted copy
Package copied to a temp folder; `sh verify-it-yourself/run_checks.sh` (taskpolicy -b) printed: 19568 words, 191443528 pairs, histogram {4: 1704077, 6: 18169051, 8: 75304561, 10: 96265839}, route 1 minimum distance 4, route 2 97840 subsets of size 4 with 0 clashes, OK A(41,4,5) >= 19568, three planted bugs rejected, last line PASS. Wall time 6m57s (3m51s user; background priority). No __pycache__ folder in the copy.
Corrupted copies: (a) last word replaced by word 0 with one 1 moved (distance 2 from word 0); (b) last word replaced by a duplicate of word 0. Own checker: (a) INVALID, minimum distance 2, 5 violating pairs; (b) INVALID, 1 duplicate. check_cw.py: (a) "route 2: 5 (t+1)-subsets occur in two words", FAIL, exit 1; (b) "route 1: 1 pairs at distance < 4", FAIL, exit 1.

## 3. Lineage
Downloaded https://aeb.win.tue.nl/codes/cwc/d4/a40.4.5.17504H with one plain curl: `$BASE=16` line plus 17504 hex words (sha256 6a6297ca95ddcb2fb5433fe6f61e5e098d4a7f9669f30a12cfd7c76afadab78c). Own parse: 17504 distinct words, all weight 5, highest bit used 40 (so coordinate 40 is zero when read as length 41); own checker on them as length-41 words: VALID, minimum distance 4. The page Andw.html lists this file as 17504 (label Piv) for A(40,4,5) and 19258 (label p) as the A(41,4,5) lower bound.
Shared words between the start code and the object (own count, set intersection): 17059. Claimed in README and COMMANDS.md: 17059. Match.

## 4. Method smoke test and log
hunt3.c of this package built with `cc -O3 -march=native`; `./hunt3 41 4 5 start.txt out.txt 30 1` (taskpolicy -b) from the 17504 hex words. Output ended with "start 17504 best 19556 iters 174592" (19556 reached at about 22 s of the 30). out.txt written (hex words), converted to 0/1 and checked with my own checker: 19556 words, VALID, minimum distance 4. Growth was not required; it is consistent with the claimed 19568 from a longer slice (302 s).
Log logs/progress-41-4-5.log: 3 slices, 302 s + 301 s + 302 s = 905 s, matching "3 slices (905 seconds)" in COMMANDS.md; first slice 18860 -> 19568 (gain +708), later ones 19568 -> 19568. README's chain 17504 -> 19568 is consistent with COMMANDS.md, which states that 18860 is an older code not used as start by the slice.

## 5. Problems found
Minor: the log's first line shows "18860 -> 19568" while README says "17504 -> 19568"; COMMANDS.md explains it (18860 is the best older code held; the slice started from ext0 = the 17504 code with a zero coordinate). Not reproduced byte for byte by design. Nothing material.

pass: true
