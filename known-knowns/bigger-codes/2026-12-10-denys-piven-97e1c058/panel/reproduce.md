# REPRODUCE verdict: constant-weight-codes, cell A(58,4,5)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T22:27:51Z

## 1. Own check (written before reading verify-it-yourself/)
I wrote my own checker in C from the definition (uint64_t words, __builtin_popcountll, cc -O3). Object format: positions, 5 characters per line; header lines starting with `#` skipped. Checks: every line has the right length (or valid strictly increasing positions below n=58), weight exactly 5, all words distinct, minimum Hamming distance over ALL pairs (no sampling), count M.
- Result: M=80982, malformed lines 0, wrong weight 0, duplicates 0, min_distance=4, pairs below 4: 0 -> VALID.
- sha256 of the object file computed with shasum -a 256: 97e1c0583a7f9d6649209de40dacf4a9b80ebdaa113835865765db6f2f1422ee; equals the 8-hex prefix in README and the full value in INDEX.csv.
- Cell on the public page (https://aeb.win.tue.nl/codes/Andw.html, Last-Modified Thu, 10 Dec 2026 20:15:31 GMT as in README): h3 "Bounds on A(n,4,5)"; the table shows 80981 (label Piv), linking cwc/d4/a58.4.5.80981H. Upper bound: no upper bound printed in this list; the Johnson bound recomputed by me is 83311, as stated in README. The object has 80982 words, 1 more than the table's 80981.

## 2. Package checker and corrupted copy
- Copied the package to a temp folder and ran `sh verify-it-yourself/run_checks.sh` there: about 113 s wall (64 s CPU) at background priority. Last line: PASS. 3,279,001,671 pairs; the package checker uses neighbourhood lookups (21,460,230 lookups, 0 hits) plus the 4-subset route (404,910 subsets, 0 clashes). Planted-bug copies of the package's own script: all three reported as rejected, PLANTED_BUGS: PASS. No __pycache__ folder appeared in the copy.
- Corrupted copy 1 (one word replaced by a word at distance 2 from another word, weight kept): my checker: min_distance=2, pairs_below_d=5, INVALID; package check_cw.py: "route 1: 10 ordered pairs at distance < 4", "route 2: 5 (t+1)-subsets occur in two words", FAIL, exit 1.
- Corrupted copy 2 (one word replaced by a duplicate of another): my checker: duplicates=1, min_distance=0, INVALID; package check_cw.py: "1 duplicate words", FAIL, exit 1.

## 3. Lineage
- Downloaded the start code with one plain curl from the URL in the brief for this cell: 80981 words (file has a `$BASE=16` line plus 80981 hex lines). Parsed as 64-bit integers (bit i = coordinate i): all weight 5, distinct, within n=58, minimum distance 4 over all pairs, so it is a valid code of the stated size.
- Words common to the object and the start code, computed by sorting both as 64-bit words and merging: 80518. README and how-we-built-it/COMMANDS.md claim 80518. Match.
- The start code is the table's current code of this cell (label Piv), as README says.

## 4. Method smoke test and log
- Built how-we-built-it/hunt3.c of this package (`cc -O3 -march=native -o hunt3 hunt3.c`, no errors) and ran `./hunt3 58 4 5 start.txt out.txt 30 1` from the start code written as hex words: space 4582116, 265 neighbours per word, start 80981, after fill 80981; final line "start 80981 best 80981 iters 107072". No out.txt was written (the tool writes it only when the code grew; no growth in 30 s), so there was no output code to check with my checker. The start code was accepted and left unchanged, which is the expected validity result; growth is not required.
- Log how-we-built-it/logs: 10 slices, 303+303+303+304+304+304+306+307+306+307 = 3047 s; the sum equals the total in COMMANDS.md. Size chain in the log: 80981 held for six slices (+0 each), then 80981 -> 80982 (+1, seventh slice), then three slices +0. Matches README/COMMANDS.md ("sizes 80981 -> ... -> 80982").

## 5. Problems found
None material. Minor: the smoke test could not exercise the validity of a written output because no growth happened in 30 s; the search is stated as not reproducible byte for byte, and the claim rests on the object and the checkers, which I verified independently.

pass: true
