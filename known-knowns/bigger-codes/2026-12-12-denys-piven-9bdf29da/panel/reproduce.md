# REPRODUCE verdict: constant-weight-codes, cell A(26,6,11)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-12T11:09:43Z

## 1. Own check (written before reading verify-it-yourself/)
Own checker written from the definition (C, uint64_t words, __builtin_popcountll, cc -O3): skips the one `#` description line, requires length 26 over the alphabet 0/1, weight exactly 11, all words distinct (sort and compare neighbours), and the Hamming distance of ALL pairs (no sampling) at least 6.
Result on the object: M=12727, format errors 0, duplicates 0, minimum pairwise distance 6, pairs below 6: 0. Own checker: OK.
sha256 of the object: 9bdf29dacdd50392b4c7f478d9b40cc7aee9fe6508443c263dd153700584f5a1. It equals the full value in INDEX.csv and the 8-hex prefix 9bdf29da in README.

## 2. Package checker and corrupted copy
A copy of the package (without panel/) was run with `sh verify-it-yourself/run_checks.sh`: last line PASS (distance histogram over 80981901 pairs, route 1 minimum distance 6, route 2: 699985 subsets of size 9, 0 clashes, OK: A(26,6,11) >= 12727, PLANTED_BUGS: PASS); no __pycache__ folder appeared in the copy or in the package.
Corrupted copies of the object (one word replaced by a word at distance 2 from another word of the code, same weight; and one word replaced by a duplicate of another word):
- distance-2 copy: check_cw.py exit 1, last line FAIL (27 pairs at distance < 6; 36 subsets occur in two words); own checker: min distance 2, FAIL.
- duplicate copy: check_cw.py exit 1, last line FAIL (1 duplicate words, 1 pair at distance < 6); own checker: 1 duplicate, FAIL.

## 3. Lineage
Downloaded the hosted start code (a26.6.11.12724H) with one plain curl: `$BASE=16` line, then 12724 hex words, all distinct, all bits below 26; my checker (read as 0/1 words of length 26) confirms weight 11 and minimum distance 6, so it is a valid code of the stated size. The cell on the public table page (Last-Modified Fri, 11 Dec 2026 12:42:13 GMT) reads 12724<sup>Ali</sup>-42017<sup>Mo</sup>, as in README.
Shared words between object and start code (bit i = coordinate i): 12448; claimed 12448 in README and COMMANDS.md. Match.
Claimed size chain 12724 -> 12726 -> 12727 matches the log (below). The package says the object descends from the table code through slices from the best code held; the log shows the first gain slice with `seed best`, consistent with that.

## 4. Method smoke test and log
Built hunt3 from the package's hunt3.c (cc -O3 -march=native) and ran `./hunt3 26 6 11 start.txt out.txt 30 1` from the 12724 hex words (as taskpolicy -b). It accepted the start as a valid code (space 7726160, 5940 neighbours per word) and printed `start 12724 best 12724 iters 78784`, exit 0. No growth in 30 s, so out.txt was not written (the program writes it only when the code grew); validity of a grown code could therefore not be checked. Growth was not required.
Log (progress-26-6-11.log): 12 slices, sum of seconds 3698, chain by before/after columns 12724 -> 12726 -> 12727 with each gain equal to after minus before and each slice's before equal to the previous after. README/COMMANDS.md say 12 slices, 3698 seconds, sizes 12724 -> 12726 -> 12727. Match.

## 5. Problems found
None that affect validity. Minor: the 30-second smoke run did not grow the code, so only the start-code acceptance was exercised, not an output file; the table cell could only be compared at the fetch time of this review, the page's Last-Modified header is the one stated in README.

pass: true
