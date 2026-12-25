# Verification Receipt: 2026-12-25-jawfish5-gif-5d0f98b4

Command: `bash verify-it-yourself/run_checks.sh` (exit code 0)

```text
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. compile the C verifier fresh (gcc -O2 -Wall -Wextra) into a temporary folder
gcc -O2 -Wall -Wextra verify-it-yourself/verify_arc.c: compiled
no compiler warnings
== 3. positive checks (both verifiers)
C verifier accepts the object:
    C verifier: ring T4 built from its definition; ring axioms OK: addition abelian group, multiplication associative, both distributive laws, identity 1, units=12 == q^2-q=12, radical=4 elements with radical^2=0, residue field of size 4, commutative=no
    C verifier: T4 left/right multiplication: X*w = 12, w*X = 8 (points are free rank-1 right submodules, scaled on the right; lines are given by left coefficient rows)
    C verifier: PHG(2,T4): canonical points=336, lines=336, each line has 20 points
    C verifier: listed points=222, all canonical and distinct; incidence checked over all 336 lines; max_on_line=14; line spectrum {2: 7, 8: 2, 10: 33, 12: 18, 14: 276}
    ACCEPT: (222,14)-arc of PHG(2,T4): 222 distinct canonical points, max_on_line=14 <= 14 over all 336 lines, and k=222 > 219 (live lower bound, arXiv:2409.02099 Table 5)
PY verifier accepts the object:
    Python verifier: ring T4: T4 = F4[X; a->a^2]/(X^2) (skew: X*a = a^2*X), element code a + 4*b means a + b*X with a, b in F4 = {0,1,w,w+1} coded 0,1,2,3
    Python verifier: ring axioms OK: addition abelian group, multiplication associative, both distributive laws, identity 1, units=12 == q^2-q=12, radical=4 elements with radical^2=0, residue field of size 4, commutative=no
    Python verifier: T4 left/right multiplication: X*w = 12, w*X = 8 (points are free rank-1 right submodules, scaled on the right; lines are given by left coefficient rows)
    Python verifier: PHG(2,T4): canonical points=336, lines=336, each line has 20 points
    Python verifier: listed points=222, all canonical and distinct; incidence checked over all 336 lines; max_on_line=14; line spectrum {2: 7, 8: 2, 10: 33, 12: 18, 14: 276}
    ACCEPT: (222,14)-arc of PHG(2,T4): 222 distinct canonical points, max_on_line=14 <= 14 over all 336 lines, and k=222 > 219 (live lower bound, arXiv:2409.02099 Table 5)
== 4. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection line)
copy OK (cmp identical, before mutations): object
copy OK (cmp identical, before mutations): C verifier source
copy OK (cmp identical, before mutations): Python verifier
mutations verified: (a) appended a copy of file line 2 only; (b) replaced file line 2 by 0 2 2 only; (b2) replaced file line 2 by 0 0 0 only; (c) appended 0 0 1 only; (d) kept header and the first 219 points only; (e1) changed one coordinate of file line 3 to 16 only; (e2) removed one coordinate of file line 3 only
-- (a) duplicate point (copy of file line 2 appended)
rejected (exit 1) by C verifier, duplicate point: REJECT: duplicate point at line 224: (0 1 1) already appears at line 2
rejected (exit 1) by PY verifier, duplicate point: REJECT: duplicate point at line 224: (0 1 1) already appears at line 2
-- (b) non-canonical point coordinate (file line 2 replaced by a right multiple whose leftmost unit coordinate is not 1)
rejected (exit 1) by C verifier, non-canonical point: REJECT: point at line 2 is not canonical: (0 2 2), leftmost unit coordinate is 2, not 1
rejected (exit 1) by PY verifier, non-canonical point: REJECT: point at line 2 is not canonical: (0 2 2), leftmost unit coordinate is 2, not 1
-- (b2) non-free point (file line 2 replaced by 0 0 0, no unit coordinate)
rejected (exit 1) by C verifier, non-free point: REJECT: point at line 2 is not a free point: (0 0 0) has no unit coordinate
rejected (exit 1) by PY verifier, non-free point: REJECT: point at line 2 is not a free point: (0 0 0) has no unit coordinate
-- (c) added point causing a line to exceed n incidences
rejected (exit 1) by C verifier, added point, max_on_line > n: REJECT: max_on_line 15 exceeds n=14 (line (0 1 0) contains 15 arc points)
rejected (exit 1) by PY verifier, added point, max_on_line > n: REJECT: max_on_line 15 exceeds n=14 (line (0 1 0) contains 15 arc points)
-- (d) arc truncated to k=219 points, failing k > 219
rejected (exit 1) by C verifier, truncated arc: REJECT: arc size k=219 is not strictly greater than the live lower bound 219
rejected (exit 1) by PY verifier, truncated arc: REJECT: arc size k=219 is not strictly greater than the live lower bound 219
-- (e1) out-of-range ring element (one coordinate of file line 3 replaced by 16)
rejected (exit 1) by C verifier, out-of-range ring element: REJECT: ring element out of range at line 3: 16 is not in 0..15
rejected (exit 1) by PY verifier, out-of-range ring element: REJECT: ring element out of range at line 3: 16 is not in 0..15
-- (e2) malformed line (third coordinate removed from file line 3)
rejected (exit 1) by C verifier, malformed line: REJECT: malformed line 3: expected three non-negative integers
rejected (exit 1) by PY verifier, malformed line: REJECT: malformed line 3: expected three non-negative integers
-- usage errors exit 2, distinct from a mathematical rejection (exit 1)
usage error exits 2 in both verifiers
copy OK (cmp identical, after mutations): object
copy OK (cmp identical, after mutations): C verifier source
copy OK (cmp identical, after mutations): Python verifier
negative controls: every control rejected by both verifiers, each with exit 1 and its exact mathematical rejection line
== 5. package left clean
no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file in the package
SHA256SUMS: still all OK after the checks
PASS
```
