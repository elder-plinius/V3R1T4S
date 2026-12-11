# REPRODUCE verdict: constant-weight-codes, cell A(51,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-11T21:15:11Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker in C (uint64_t, __builtin_popcountll, cc -O3), all pairs, no sampling. Input: object/A-51-4-5-47797words.txt (comment line skipped), n=51, w=5. Checks: each line has exactly 5 characters, decoded with 0-9, A-Z, a-z, +, / ; positions strictly increasing and below 51; weight exactly 5; all words distinct (sort and compare neighbours); minimum Hamming distance over all 1,142,252,706 pairs.
Output: M=47797, distinct ok, mindist=4, VALID (under 1 s).
sha256 of the object: 5cc97ceb2427fa854f76a4bc1e0cf41a5c48e0e9d3fbff6239700edaf052bf8a; equals the full value in INDEX.csv and the prefix 5cc97ceb in README.
Own checker on corrupted copies of the object: one word replaced by a word at distance 2 from another gives mindist=2, INVALID; one duplicated word gives DUPLICATE (rejected).
Johnson bound 49980 from RECORD.md derivation (24 -> 392 -> 4900 -> 49980) recomputed by hand: 48/2=24, floor(49/3*24)=392, floor(50/4*392)=4900, floor(51/5*4900)=49980. Claim 47797 is above 47460 and below 49980.

## 2. Package checker and corrupted copy
Copied the package to a temp folder and ran sh verify-it-yourself/run_checks.sh (about 31 s wall, at background priority). Printed the sha256 (matches), words 47797 distinct 47797, route 1 (10993310 lookups, 0 hits, min distance >= 4), route 2 (238985 4-subsets, 0 clashes), "OK: A(51,4,5) >= 47797", three planted bugs each rejected, PLANTED_BUGS: PASS. Last line: PASS. No __pycache__ folder appeared.
Corrupted copies (one word changed to distance 2 from another; one duplicated word) run through verify-it-yourself/check_cw.py: both end in FAIL (distance copy: "8 ordered pairs at distance < 4" and "4 (t+1)-subsets occur in two words"; duplicate copy: "1 duplicate words"). My own checker rejects both as well (section 1).

## 3. Lineage
One plain curl each of https://aeb.win.tue.nl/codes/cwc/d4/a51.4.5.47460H (line $BASE=16, then 47460 hex words) and https://aeb.win.tue.nl/codes/cwc/d4/a50.4.5.43960H (line $BASE=16, then 43960 hex words). My checker, hex mode, bit i = coordinate i: the 47460-word code is valid (distinct, mindist 4, weight 5, n=51); the 43960-word code, read as length 51 with coordinate 50 zero (highest set bit is 49), is valid (distinct, mindist 4).
Shared words with the object (set intersection of 64-bit words, object decoded to the same bit order): with the 47460-word table code 3564 (claimed 3564); with the zero-extended 43960-word code 42216 (claimed 42216). Both match exactly.
The low overlap with the cell's own table code (3564 of 47460) agrees with the stated lineage through the seed ext0 from A(50,4,5) (42216 of 43960 shared).

## 4. Method smoke test and log
Built how-we-built-it/hunt3.c with cc -O3 -march=native without warnings or errors. Ran ./hunt3 51 4 5 start.txt out.txt 30 1 from the table's 47460-word code (written as hex words). Printed: "space 2349060, 230 neighbours per word, start 47460, after fill 47460, profile 0, cache off" and "start 47460 best 47460 iters 298112". No growth in 30 s, so out.txt was not written (as documented: it is written only when the code grew). Start file was valid (section 3). Growth was not required.
Log how-we-built-it/logs/progress-51-4-5.log: 32 slice lines, seconds sum to 10154 (README/COMMANDS: 32 slices, 10154 seconds). Best-size chain from the log: 47460 -> 47729 -> 47771 -> 47781 -> 47784 -> 47785 -> 47786 -> 47791 -> 47794 -> 47797, gains sum to 337 = 47797 - 47460; matches the chain in README/COMMANDS. Seven slices carry "seed ext0" (14:46, 15:01, 15:42, 18:33, 18:54, 19:30, 20:28); two of them gained: 14:46 (47460 -> 47729) and 18:33 (47786 -> 47791, above the best then held), after which the 47794 and 47797 gains came from "seed best" slices (18:44, 19:19). This matches the lineage text (43960 -> 47791 -> 47794 -> 47797). Slices after the last gain (19:41 onward) gave nothing, consistent with the final size 47797.

## 5. Problems found
None material. Minor: the log is local time (UTC+2) and not UTC, as its header says; the search is not reproducible byte for byte, as the package itself states. The smoke test shows validity of the start and the program running, not growth.

pass: true
