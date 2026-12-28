# Receipts

Real output of `TMPDIR=/var/tmp bash verify-it-yourself/run_checks.sh`, run from the package folder:

```
== 1. sha256sum -c SHA256SUMS and witness hash
SHA256SUMS: all OK
object/A193838_20_k32.txt sha256 5488a15359d42d84e67256bcde5adaa46e55dd04f2e744f591356ae068c953c5 matches
== 2. compile the C verifier fresh (gcc -std=c11 -O2 -Wall -Wextra) into /var/tmp/tmp.M7USVlCDmL
gcc -std=c11 -O2 -Wall -Wextra verify-it-yourself/verify_c.c: compiled
no compiler warnings
== 3. positive checks on the witness (both verifiers)
C verifier accepts the witness object/A193838_20_k32.txt (exit 0): ACCEPT: A193838(20) <= 32: 20 distinct integer points in canonical position, bounding box 32 x 32 fits in a 32 x 32 grid, all 190 squared distances pairwise distinct, and k = 32 < live upper bound U = 33
PY verifier accepts the witness object/A193838_20_k32.txt (exit 0): ACCEPT: A193838(20) <= 32: 20 distinct integer points in canonical position, bounding box 32 x 32 fits in a 32 x 32 grid, all 190 squared distances pairwise distinct, and k = 32 < live upper bound U = 33
== 4. calibration baselines
copy OK (cmp identical, before checks): calibration baseline a(14) = 18
copy OK (cmp identical, before checks): calibration baseline 20 points in the 33 x 33 grid
C verifier accepts calibration baseline (14 points, 18 x 18, exact a(14) = 18) (exit 0): ACCEPT (geometry only): 14 distinct integer points in canonical position, bounding box 18 x 18 fits in a 18 x 18 grid, all 91 squared distances pairwise distinct; bound comparison skipped
C verifier accepts calibration baseline (20 points, 33 x 33, previously known size) (exit 0): ACCEPT (geometry only): 20 distinct integer points in canonical position, bounding box 30 x 33 fits in a 33 x 33 grid, all 190 squared distances pairwise distinct; bound comparison skipped
PY verifier accepts calibration baseline (14 points, 18 x 18, exact a(14) = 18) (exit 0): ACCEPT (geometry only): 14 distinct integer points in canonical position, bounding box 18 x 18 fits in a 18 x 18 grid, all 91 squared distances pairwise distinct; bound comparison skipped
PY verifier accepts calibration baseline (20 points, 33 x 33, previously known size) (exit 0): ACCEPT (geometry only): 20 distinct integer points in canonical position, bounding box 30 x 33 fits in a 33 x 33 grid, all 190 squared distances pairwise distinct; bound comparison skipped
rejected (exit 1) by C verifier, calibration: previously known 20-point 33 x 33 baseline is not an improvement: REJECT: k = 33 is not strictly less than the live upper bound U = 33
rejected (exit 1) by PY verifier, calibration: previously known 20-point 33 x 33 baseline is not an improvement: REJECT: k = 33 is not strictly less than the live upper bound U = 33
copy OK (cmp identical, after checks): calibration baseline a(14) = 18
copy OK (cmp identical, after checks): calibration baseline 20 points in the 33 x 33 grid
== 5. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection line)
copy OK (cmp identical, before mutations): witness
copy OK (cmp identical, before mutations): C verifier source
copy OK (cmp identical, before mutations): Python verifier
mutations built: (a) line 2, (b) line 1, (c) line 20, (d) line 20 deleted; each changes only the intended line
mutation builder: OK
rejected (exit 1) by C verifier, (a) duplicate point: REJECT: duplicate point: (0, 4) appears on point 1 and point 2
rejected (exit 1) by C verifier, (b) duplicate squared distance: REJECT: duplicate squared distance: d^2 = 905 occurs for points 1 and 10 and for points 3 and 18
rejected (exit 1) by C verifier, (c) out-of-bounds coordinate k = 32: REJECT: out-of-bounds coordinate: point 20 (32, 32) is outside {0, ..., 31}^2 for k = 32
rejected (exit 1) by C verifier, (d) wrong point count: REJECT: wrong point count: file lists 19 points, expected n = 20
rejected (exit 1) by PY verifier, (a) duplicate point: REJECT: duplicate point: (0, 4) appears on point 1 and point 2
rejected (exit 1) by PY verifier, (b) duplicate squared distance: REJECT: duplicate squared distance: d^2 = 905 occurs for points 1 and 10 and for points 3 and 18
rejected (exit 1) by PY verifier, (c) out-of-bounds coordinate k = 32: REJECT: out-of-bounds coordinate: point 20 (32, 32) is outside {0, ..., 31}^2 for k = 32
rejected (exit 1) by PY verifier, (d) wrong point count: REJECT: wrong point count: file lists 19 points, expected n = 20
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
