# Receipts

Real output of `TMPDIR=/var/tmp bash verify-it-yourself/run_checks.sh`, run from the package folder:

```
== 1. sha256sum -c SHA256SUMS and witness hash
SHA256SUMS: all OK
object/A193838_21_k35.txt sha256 9ef4ec30dfe0ba456e1b14823672d55acd338bdc29b50d774f6d19e1c7f7a6d4 matches
== 2. compile the C verifier fresh (gcc -std=c11 -O2 -Wall -Wextra) into /var/tmp/tmp.j8jfVwqCeo
gcc -std=c11 -O2 -Wall -Wextra verify-it-yourself/verify_c.c: compiled
no compiler warnings
== 3. positive checks on the witness (both verifiers)
C verifier accepts the witness object/A193838_21_k35.txt (exit 0): ACCEPT: A193838(21) <= 35: 21 distinct integer points in canonical position, bounding box 35 x 35 fits in a 35 x 35 grid, all 210 squared distances pairwise distinct, and k = 35 < live upper bound U = 36
PY verifier accepts the witness object/A193838_21_k35.txt (exit 0): ACCEPT: A193838(21) <= 35: 21 distinct integer points in canonical position, bounding box 35 x 35 fits in a 35 x 35 grid, all 210 squared distances pairwise distinct, and k = 35 < live upper bound U = 36
== 4. calibration baselines
copy OK (cmp identical, before checks): calibration baseline a(14) = 18
copy OK (cmp identical, before checks): calibration baseline 21 points in the 36 x 36 grid
C verifier accepts calibration baseline (14 points, 18 x 18, exact a(14) = 18) (exit 0): ACCEPT (geometry only): 14 distinct integer points in canonical position, bounding box 18 x 18 fits in a 18 x 18 grid, all 91 squared distances pairwise distinct; bound comparison skipped
C verifier accepts calibration baseline (21 points, 36 x 36, previously known size) (exit 0): ACCEPT (geometry only): 21 distinct integer points in canonical position, bounding box 35 x 36 fits in a 36 x 36 grid, all 210 squared distances pairwise distinct; bound comparison skipped
PY verifier accepts calibration baseline (14 points, 18 x 18, exact a(14) = 18) (exit 0): ACCEPT (geometry only): 14 distinct integer points in canonical position, bounding box 18 x 18 fits in a 18 x 18 grid, all 91 squared distances pairwise distinct; bound comparison skipped
PY verifier accepts calibration baseline (21 points, 36 x 36, previously known size) (exit 0): ACCEPT (geometry only): 21 distinct integer points in canonical position, bounding box 35 x 36 fits in a 36 x 36 grid, all 210 squared distances pairwise distinct; bound comparison skipped
rejected (exit 1) by C verifier, calibration: previously known 21-point 36 x 36 baseline is not an improvement: REJECT: k = 36 is not strictly less than the live upper bound U = 36
rejected (exit 1) by PY verifier, calibration: previously known 21-point 36 x 36 baseline is not an improvement: REJECT: k = 36 is not strictly less than the live upper bound U = 36
copy OK (cmp identical, after checks): calibration baseline a(14) = 18
copy OK (cmp identical, after checks): calibration baseline 21 points in the 36 x 36 grid
== 5. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection line)
copy OK (cmp identical, before mutations): witness
copy OK (cmp identical, before mutations): C verifier source
copy OK (cmp identical, before mutations): Python verifier
mutations built: (a) line 2, (b) line 1, (c) line 21, (d) line 21 deleted; each changes only the intended line
mutation builder: OK
rejected (exit 1) by C verifier, (a) duplicate point: REJECT: duplicate point: (0, 4) appears on point 1 and point 2
rejected (exit 1) by C verifier, (b) duplicate squared distance: REJECT: duplicate squared distance: d^2 = 1700 occurs for points 1 and 13 and for points 2 and 14
rejected (exit 1) by C verifier, (c) out-of-bounds coordinate k = 35: REJECT: out-of-bounds coordinate: point 21 (35, 35) is outside {0, ..., 34}^2 for k = 35
rejected (exit 1) by C verifier, (d) wrong point count: REJECT: wrong point count: file lists 20 points, expected n = 21
rejected (exit 1) by PY verifier, (a) duplicate point: REJECT: duplicate point: (0, 4) appears on point 1 and point 2
rejected (exit 1) by PY verifier, (b) duplicate squared distance: REJECT: duplicate squared distance: d^2 = 1700 occurs for points 1 and 13 and for points 2 and 14
rejected (exit 1) by PY verifier, (c) out-of-bounds coordinate k = 35: REJECT: out-of-bounds coordinate: point 21 (35, 35) is outside {0, ..., 34}^2 for k = 35
rejected (exit 1) by PY verifier, (d) wrong point count: REJECT: wrong point count: file lists 20 points, expected n = 21
copy OK (cmp identical, after mutations): witness
copy OK (cmp identical, after mutations): C verifier source
copy OK (cmp identical, after mutations): Python verifier
negative controls: all four controls rejected by both verifiers, each with exit 1 and its exact mathematical rejection line
== 6. usage errors exit 2
usage error exits 2 in both verifiers
== 7. package left clean
no __pycache__, *.pyc, compiled binary or hidden file in the package
SHA256SUMS: still all OK after the checks
PASS
```
