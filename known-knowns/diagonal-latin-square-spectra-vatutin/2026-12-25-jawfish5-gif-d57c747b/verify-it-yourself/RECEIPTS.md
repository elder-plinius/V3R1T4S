# RECEIPTS.md: real output of bash verify-it-yourself/run_checks.sh

Run from the package folder, 2026-12-25T15:53:29Z (UTC), exit status 0.

```
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. compile the C verifier fresh (gcc -O2) into a temporary folder
gcc -O2 verify-it-yourself/verify_dls_intercalates.c: compiled
== 3. positive checks (both verifiers)
C verifier accepts the object:
    C verifier: n=18 grid=18x18 symbols=0..17 rows=permutation columns=permutation main_diagonal=permutation anti_diagonal=permutation diagonal_latin_square=yes intercalates=3
    ACCEPT: diagonal Latin square of order 18 with 3 intercalates == 3 and 3 < 6
PY verifier accepts the object:
    Python verifier: n=18 grid=18x18 symbols=0..17 rows=permutation columns=permutation main_diagonal=permutation anti_diagonal=permutation diagonal_latin_square=yes intercalates=3
    ACCEPT: diagonal Latin square of order 18 with 3 intercalates == 3 and 3 < 6
C verifier: Vatutin's live baseline n=18 square (proving list of Nov 14 2026, a(18)<=6) is a diagonal Latin square with 6 intercalates
C verifier: intermediate square (start of the seed-1823 run) is a diagonal Latin square with 4 intercalates
PY verifier: Vatutin's live baseline n=18 square (proving list of Nov 14 2026, a(18)<=6) is a diagonal Latin square with 6 intercalates
PY verifier: intermediate square (start of the seed-1823 run) is a diagonal Latin square with 4 intercalates
== 4. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection line)
copy OK (cmp identical, before mutations): object
copy OK (cmp identical, before mutations): Vatutin live baseline n=18 square
copy OK (cmp identical, before mutations): intermediate square
copy OK (cmp identical, before mutations): C verifier source
copy OK (cmp identical, before mutations): Python verifier
mutations verified: (a) row violation swaps cells (1,0),(2,0): rows 1,2 broken, columns and both diagonals intact; (b) column violation swaps cells (0,1),(0,2): columns 1,2 broken, rows and both diagonals intact; (c) main-diagonal mutation changes only (3,2),(3,16),(16,2),(16,16): stays Latin, anti-diagonal intact, main diagonal broken; (d) anti-diagonal mutation changes only (0,14),(0,17),(10,14),(10,17): stays Latin, main diagonal intact, anti-diagonal broken; (f) out-of-range cell (4,9) only; last line removed only
copy OK (cmp identical, after mutations): object
copy OK (cmp identical, after mutations): Vatutin live baseline n=18 square
copy OK (cmp identical, after mutations): intermediate square
copy OK (cmp identical, after mutations): C verifier source
copy OK (cmp identical, after mutations): Python verifier
-- (a) row Latin violation (entries (1,0) and (2,0) of column 0 exchanged; rows 1 and 2 broken, columns and both diagonals intact)
rejected (exit 1) by C verifier, row Latin violation: REJECT: row 1 is not a permutation of 0..17 (repeats symbol 10)
rejected (exit 1) by PY verifier, row Latin violation: REJECT: row 1 is not a permutation of 0..17
-- (b) column Latin violation (entries (0,1) and (0,2) of row 0 exchanged; columns 1 and 2 broken, rows and both diagonals intact)
rejected (exit 1) by C verifier, column Latin violation: REJECT: column 1 is not a permutation of 0..17 (repeats symbol 16)
rejected (exit 1) by PY verifier, column Latin violation: REJECT: column 1 is not a permutation of 0..17
-- (c) main-diagonal violation, square still Latin and anti-diagonal still intact (intercalate switch on rows 3, 16 and columns 2, 16)
rejected (exit 1) by C verifier, main-diagonal violation: REJECT: main diagonal is not a permutation of 0..17 (repeats symbol 3)
rejected (exit 1) by PY verifier, main-diagonal violation: REJECT: main diagonal is not a permutation of 0..17
-- (d) anti-diagonal violation, square still Latin and main diagonal still intact (intercalate switch on rows 0, 10 and columns 14, 17)
rejected (exit 1) by C verifier, anti-diagonal violation: REJECT: anti-diagonal is not a permutation of 0..17 (repeats symbol 17)
rejected (exit 1) by PY verifier, anti-diagonal violation: REJECT: anti-diagonal is not a permutation of 0..17
-- (e) Vatutin's live baseline square for n = 18 (6 intercalates), a valid diagonal Latin square, checked against --expect 3
rejected (exit 1) by C verifier, Vatutin live n=18 baseline (6 intercalates) vs --expect 3: REJECT: intercalate count 6 does not equal expected 3
rejected (exit 1) by PY verifier, Vatutin live n=18 baseline (6 intercalates) vs --expect 3: REJECT: intercalate count 6 does not equal expected 3
rejected (exit 1) by C verifier, intermediate square (4 intercalates) vs --expect 3: REJECT: intercalate count 4 does not equal expected 3
rejected (exit 1) by PY verifier, intermediate square (4 intercalates) vs --expect 3: REJECT: intercalate count 4 does not equal expected 3
-- (e2) the object itself must fail a strict bound it does not beat: --bar 3
rejected (exit 1) by C verifier, object vs bar 3: REJECT: intercalate count 3 is not strictly less than 3
rejected (exit 1) by PY verifier, object vs bar 3: REJECT: intercalate count 3 is not strictly less than 3
-- (f1) out-of-range symbol (entry (4,9) replaced by 18)
rejected (exit 1) by C verifier, out-of-range symbol: REJECT: entry out of range at (4,9): 18 is not in 0..17
rejected (exit 1) by PY verifier, out-of-range symbol: REJECT: entry out of range at (4,9): 18 is not in 0..17
-- (f2) wrong dimension (last row removed, 17 rows)
rejected (exit 1) by C verifier, wrong dimension: REJECT: expected 18 rows, got 17
rejected (exit 1) by PY verifier, wrong dimension: REJECT: expected 18 rows, got 17
-- usage errors exit 2, distinct from a mathematical rejection (exit 1)
usage error exits 2 in both verifiers
negative controls: every control rejected by both verifiers, each with exit 1 and its exact mathematical rejection line
== 5. package left clean
no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file in the package
SHA256SUMS: still all OK after the checks
PASS
```
