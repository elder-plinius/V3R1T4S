# REPRODUCE verdict: constant-weight-codes, cell A(57,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T22:27:51Z

## 1. Own check (written before reading verify-it-yourself/)
I wrote my own checker in C from the definition (uint64_t words, __builtin_popcountll, cc -O3). Object format: positions, 5 characters per line; header lines starting with `#` skipped. Checks: every line has the right length (or valid strictly increasing positions below n=57), weight exactly 5, all words distinct, minimum Hamming distance over ALL pairs (no sampling), count M.
- Result: M=75729, malformed lines 0, wrong weight 0, duplicates 0, min_distance=4, pairs below 4: 0 -> VALID.
- sha256 of the object file computed with shasum -a 256: 50a0e7e2ceb005bea1b7a42ac7c919d152a25a11f447adef51f10ad40f7221b2; equals the 8-hex prefix in README and the full value in INDEX.csv.
- Cell on the public page (https://aeb.win.tue.nl/codes/Andw.html, Last-Modified Thu, 10 Dec 2026 20:15:31 GMT as in README): h3 "Bounds on A(n,4,5)"; the table shows 75727 (label Piv), linking cwc/d4/a57.4.5.75727H. Upper bound: no upper bound printed in this list; the Johnson bound recomputed by me is 79002, as stated in README. The object has 75729 words, 2 more than the table's 75727.

## 2. Package checker and corrupted copy
- Copied the package to a temp folder and ran `sh verify-it-yourself/run_checks.sh` there: about 99 s wall (56 s CPU) at background priority. Last line: PASS. 2,867,402,856 pairs; the package checker uses neighbourhood lookups (19,689,540 lookups, 0 hits) plus the 4-subset route (378,645 subsets, 0 clashes). Planted-bug copies of the package's own script: all three reported as rejected, PLANTED_BUGS: PASS. No __pycache__ folder appeared in the copy.
- Corrupted copy 1 (one word replaced by a word at distance 2 from another word, weight kept): my checker: min_distance=2, pairs_below_d=5, INVALID; package check_cw.py: "route 1: 10 ordered pairs at distance < 4", "route 2: 5 (t+1)-subsets occur in two words", FAIL, exit 1.
- Corrupted copy 2 (one word replaced by a duplicate of another): my checker: duplicates=1, min_distance=0, INVALID; package check_cw.py: "1 duplicate words", FAIL, exit 1.

## 3. Lineage
- Downloaded the start code with one plain curl from the URL in the brief for this cell: 75727 words (file has a `$BASE=16` line plus 75727 hex lines). Parsed as 64-bit integers (bit i = coordinate i): all weight 5, distinct, within n=57, minimum distance 4 over all pairs, so it is a valid code of the stated size.
- Words common to the object and the start code, computed by sorting both as 64-bit words and merging: 74962. README and how-we-built-it/COMMANDS.md claim 74962. Match.
- The start code is the table's current code of this cell (label Piv), as README says.

## 4. Method smoke test and log
- Built how-we-built-it/hunt3.c of this package (`cc -O3 -march=native -o hunt3 hunt3.c`, no errors) and ran `./hunt3 57 4 5 start.txt out.txt 30 1` from the start code written as hex words: space 4187106, 260 neighbours per word, start 75727, after fill 75727; final line "start 75727 best 75727 iters 101248". No out.txt was written (the tool writes it only when the code grew; no growth in 30 s), so there was no output code to check with my checker. The start code was accepted and left unchanged, which is the expected validity result; growth is not required.
- Log how-we-built-it/logs: 7 slices, 321+307+305+309+308+307+307 = 2164 s; the sum equals the total in COMMANDS.md. Size chain in the log: 75727 -> 75728 (+1, first slice), then 75728 -> 75729 (+1, fourth slice), the three later slices +0. Matches README/COMMANDS.md ("sizes 75727 -> ... -> 75729").

## 5. Problems found
None material. Minor: the smoke test could not exercise the validity of a written output because no growth happened in 30 s; the search is stated as not reproducible byte for byte, and the claim rests on the object and the checkers, which I verified independently.

pass: true
