# REPRODUCE verdict: constant-weight-codes, cell A(49,6,6)
context: fresh reviewer (new subagent context started for the REPRODUCE role only; saw only the claim package and public pages; no access to other reviewers' files)
verdict_utc: 2026-12-10T22:27:51Z

## 1. Own check (written before reading verify-it-yourself/)
I wrote my own checker in C from the definition (uint64_t words, __builtin_popcountll, cc -O3). Object format: 0/1 lines of 49 characters (character i = coordinate i); header lines starting with `#` skipped. Checks: every line has the right length (or valid strictly increasing positions below n=49), weight exactly 6, all words distinct, minimum Hamming distance over ALL pairs (no sampling), count M.
- Result: M=10136, malformed lines 0, wrong weight 0, duplicates 0, min_distance=6, pairs below 6: 0 -> VALID.
- sha256 of the object file computed with shasum -a 256: c916686efdab93d29c8eabe44cf7e619f7521483200bea4f4ddc8196604e8854; equals the 8-hex prefix in README and the full value in INDEX.csv.
- Cell on the public page (https://aeb.win.tue.nl/codes/Andw.html, Last-Modified Thu, 10 Dec 2026 20:15:31 GMT as in README): h3 "Values of A(n,6,6)"; the table shows 10135 (label Piv) with upper bound 13793, linking cwc/d6/a49.6.6.10135H. Upper bound: 13793 as printed in the table cell. The object has 10136 words, 1 more than the table's 10135.

## 2. Package checker and corrupted copy
- Copied the package to a temp folder and ran `sh verify-it-yourself/run_checks.sh` there: about 93 s wall (49 s CPU) at background priority. Last line: PASS. 51,364,180 pairs; distance histogram in the package checker output {6: 1036294, 8: 6700424, 10: 21302736, 12: 22324726}. Planted-bug copies of the package's own script: all three reported as rejected, PLANTED_BUGS: PASS. No __pycache__ folder appeared in the copy.
- Corrupted copy 1 (one word replaced by a word at distance 2 from another word, weight kept): my checker: min_distance=2, pairs_below_d=6, INVALID; package check_cw.py: "route 1: 6 pairs at distance < 6", "route 2: 10 (t+1)-subsets occur in two words", FAIL, exit 1.
- Corrupted copy 2 (one word replaced by a duplicate of another): my checker: duplicates=1, min_distance=0, INVALID; package check_cw.py: "1 duplicate words", "route 1: 1 pairs at distance < 6", FAIL, exit 1.

## 3. Lineage
- Downloaded the start code with one plain curl from the URL in the brief for this cell: 10135 words (file has a `$BASE=16` line plus 10135 hex lines). Parsed as 64-bit integers (bit i = coordinate i): all weight 6, distinct, within n=49, minimum distance 6 over all pairs, so it is a valid code of the stated size.
- Words common to the object and the start code, computed by sorting both as 64-bit words and merging: 9850. README and how-we-built-it/COMMANDS.md claim 9850. Match.
- The start code is the table's current code of this cell (label Piv), as README says.

## 4. Method smoke test and log
- Built how-we-built-it/hunt3.c of this package (`cc -O3 -march=native -o hunt3 hunt3.c`, no errors) and ran `./hunt3 49 6 6 start.txt out.txt 30 1` from the start code written as hex words: space 13983816, 13803 neighbours per word, start 10135, after fill 10135; final line "start 10135 best 10135 iters 2944". No out.txt was written (the tool writes it only when the code grew; no growth in 30 s), so there was no output code to check with my checker. The start code was accepted and left unchanged, which is the expected validity result; growth is not required.
- Log how-we-built-it/logs: 5 slices, 313+326+328+326+330 = 1623 s; the sum equals the total in COMMANDS.md. Size chain in the log: 10135 -> 10135 (+0), 10135 -> 10136 (+1), then 10136 held for three slices. Matches README/COMMANDS.md ("sizes 10135 -> ... -> 10136").

## 5. Problems found
None material. Minor: the smoke test could not exercise the validity of a written output because no growth happened in 30 s; the search is stated as not reproducible byte for byte, and the claim rests on the object and the checkers, which I verified independently.

pass: true
