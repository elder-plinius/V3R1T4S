# Receipts

Real output of `sh verify-it-yourself/run_checks.sh`, run from this package folder on 2026-12-26. The receipt is written after the run, so SHA256SUMS lists this file too; rerunning the script reproduces the same lines.

```
$ sh verify-it-yourself/run_checks.sh
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. compile the C++ verifier fresh (g++ -O2 -Wall -Wextra -std=c++17) into a temporary folder
g++ -O2 -Wall -Wextra -std=c++17 verify-it-yourself/verify_bfs.cpp: compiled
no compiler warnings
== 3. positive checks (C++ verifier, Python verifier, Python verifier under python3 -O)
CPP verifier accepts: ACCEPT: boxes=2 spaces=26 enclosed=yes optimal_moves=155 solution_moves=155 pushes=16 states=2444 archive_italic_moves=142 margin=13
PY verifier accepts: ACCEPT: boxes=2 spaces=26 enclosed=yes optimal_moves=155 solution_moves=155 pushes=16 states=2444 archive_italic_moves=142 margin=13
PYO verifier accepts: ACCEPT: boxes=2 spaces=26 enclosed=yes optimal_moves=155 solution_moves=155 pushes=16 states=2444 archive_italic_moves=142 margin=13
== 4. tightened negative controls (every verifier; exit status exactly 1 and the exact rejection line)
copy OK (cmp identical, before mutations): object/board.sok
copy OK (cmp identical, before mutations): object/solution.txt
copy OK (cmp identical, before mutations): object/claim.txt
copy OK (cmp identical, before mutations): C++ verifier source
copy OK (cmp identical, before mutations): Python verifier source
(a) solution truncated to M-1 moves: diff shows exactly 1 changed line (line 1), only the intended change
(c) first solution character replaced by 'x': diff shows exactly 1 changed line (line 1), only the intended change
(b) boundary wall at row 1, column 3 replaced by a space: diff shows exactly 1 changed line (line 1), only the intended change
(d) goal '.' at row 6, column 2 replaced by a floor space: diff shows exactly 1 changed line (line 6), only the intended change
-- (a) solution truncated to M-1 = 154 moves
rejected (exit 1) by CPP verifier, truncated solution: REJECT: solution length 154 differs from claimed optimal_moves 155
rejected (exit 1) by PY verifier, truncated solution: REJECT: solution length 154 differs from claimed optimal_moves 155
rejected (exit 1) by PYO verifier, truncated solution: REJECT: solution length 154 differs from claimed optimal_moves 155
-- (b) leaky wall boundary (one boundary wall replaced by a space)
rejected (exit 1) by CPP verifier, leaky boundary: REJECT: floor is not enclosed: the player region reaches the outside from row 1, column 3
rejected (exit 1) by PY verifier, leaky boundary: REJECT: floor is not enclosed: the player region reaches the outside from row 1, column 3
rejected (exit 1) by PYO verifier, leaky boundary: REJECT: floor is not enclosed: the player region reaches the outside from row 1, column 3
-- (c) corrupted move character (first solution character replaced by 'x')
rejected (exit 1) by CPP verifier, corrupted move character: REJECT: illegal move character 'x' at position 1
rejected (exit 1) by PY verifier, corrupted move character: REJECT: illegal move character 'x' at position 1
rejected (exit 1) by PYO verifier, corrupted move character: REJECT: illegal move character 'x' at position 1
-- (d) box/goal count mismatch (one goal '.' replaced by a floor space)
rejected (exit 1) by CPP verifier, box/goal mismatch: REJECT: box count 2 differs from goal count 1
rejected (exit 1) by PY verifier, box/goal mismatch: REJECT: box count 2 differs from goal count 1
rejected (exit 1) by PYO verifier, box/goal mismatch: REJECT: box count 2 differs from goal count 1
-- usage errors exit 2, distinct from a mathematical rejection (exit 1)
usage error exits 2 in both verifiers
copy OK (cmp identical, after mutations): object/board.sok
copy OK (cmp identical, after mutations): object/solution.txt
copy OK (cmp identical, after mutations): object/claim.txt
copy OK (cmp identical, after mutations): C++ verifier source
copy OK (cmp identical, after mutations): Python verifier source
negative controls: all 4 controls rejected by the C++ verifier, the Python verifier and the Python verifier under python3 -O, each with exit 1 and its exact rejection line
== 5. package left clean
no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file in the package
SHA256SUMS: still all OK after the checks
PASS
```
