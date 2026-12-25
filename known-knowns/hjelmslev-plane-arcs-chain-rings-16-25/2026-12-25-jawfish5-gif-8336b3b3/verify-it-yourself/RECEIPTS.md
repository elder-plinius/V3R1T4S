# Verification Receipt: 2026-12-25-jawfish5-gif-8336b3b3

Command: `bash verify-it-yourself/run_checks.sh` (exit code 0)

```text
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. compile the C verifier fresh (gcc -O2 -Wall -Wextra) into a temporary folder
gcc -O2 -Wall -Wextra verify-it-yourself/verify_arc.c: compiled
no compiler warnings
== 3. positive checks (both verifiers)
C verifier accepts the object:
    C verifier: ring Z25 built from its definition; ring axioms OK: addition abelian group, multiplication associative, both distributive laws, identity 1, units=20 == q^2-q=20, radical=5 elements with radical^2=0, residue field of size 5, commutative=yes
    C verifier: PHG(2,Z25): canonical points=775, lines=775, each line has 30 points
    C verifier: listed points=567, all canonical and distinct; incidence checked over all 775 lines; max_on_line=23; line spectrum {2: 1, 3: 4, 9: 1, 10: 1, 13: 4, 14: 1, 15: 5, 16: 1, 17: 6, 18: 59, 19: 11, 20: 19, 21: 29, 22: 101, 23: 532}
    ACCEPT: (567,23)-arc of PHG(2,Z25): 567 distinct canonical points, max_on_line=23 <= 23 over all 775 lines, and k=567 > 565 (live lower bound, arXiv:2409.02099 Table 6)
PY verifier accepts the object:
    Python verifier: ring Z25: Z25 = Z/25Z, elements coded by their residues 0..24
    Python verifier: ring axioms OK: addition abelian group, multiplication associative, both distributive laws, identity 1, units=20 == q^2-q=20, radical=5 elements with radical^2=0, residue field of size 5, commutative=yes
    Python verifier: PHG(2,Z25): canonical points=775, lines=775, each line has 30 points
    Python verifier: listed points=567, all canonical and distinct; incidence checked over all 775 lines; max_on_line=23; line spectrum {2: 1, 3: 4, 9: 1, 10: 1, 13: 4, 14: 1, 15: 5, 16: 1, 17: 6, 18: 59, 19: 11, 20: 19, 21: 29, 22: 101, 23: 532}
    ACCEPT: (567,23)-arc of PHG(2,Z25): 567 distinct canonical points, max_on_line=23 <= 23 over all 775 lines, and k=567 > 565 (live lower bound, arXiv:2409.02099 Table 6)
== 4. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection line)
copy OK (cmp identical, before mutations): object
copy OK (cmp identical, before mutations): C verifier source
copy OK (cmp identical, before mutations): Python verifier
mutations verified: (a) appended a copy of file line 2 only; (b) replaced file line 2 by 0 0 2 only; (b2) replaced file line 2 by 0 0 0 only; (c) appended 0 1 0 only; (d) kept header and the first 565 points only; (e1) changed one coordinate of file line 3 to 25 only; (e2) removed one coordinate of file line 3 only
-- (a) duplicate point (copy of file line 2 appended)
rejected (exit 1) by C verifier, duplicate point: REJECT: duplicate point at line 569: (0 0 1) already appears at line 2
rejected (exit 1) by PY verifier, duplicate point: REJECT: duplicate point at line 569: (0 0 1) already appears at line 2
-- (b) non-canonical point coordinate (file line 2 replaced by a right multiple whose leftmost unit coordinate is not 1)
rejected (exit 1) by C verifier, non-canonical point: REJECT: point at line 2 is not canonical: (0 0 2), leftmost unit coordinate is 2, not 1
rejected (exit 1) by PY verifier, non-canonical point: REJECT: point at line 2 is not canonical: (0 0 2), leftmost unit coordinate is 2, not 1
-- (b2) non-free point (file line 2 replaced by 0 0 0, no unit coordinate)
rejected (exit 1) by C verifier, non-free point: REJECT: point at line 2 is not a free point: (0 0 0) has no unit coordinate
rejected (exit 1) by PY verifier, non-free point: REJECT: point at line 2 is not a free point: (0 0 0) has no unit coordinate
-- (c) added point causing a line to exceed n incidences
rejected (exit 1) by C verifier, added point, max_on_line > n: REJECT: max_on_line 24 exceeds n=23 (line (0 0 1) contains 24 arc points)
rejected (exit 1) by PY verifier, added point, max_on_line > n: REJECT: max_on_line 24 exceeds n=23 (line (0 0 1) contains 24 arc points)
-- (d) arc truncated to k=565 points, failing k > 565
rejected (exit 1) by C verifier, truncated arc: REJECT: arc size k=565 is not strictly greater than the live lower bound 565
rejected (exit 1) by PY verifier, truncated arc: REJECT: arc size k=565 is not strictly greater than the live lower bound 565
-- (e1) out-of-range ring element (one coordinate of file line 3 replaced by 25)
rejected (exit 1) by C verifier, out-of-range ring element: REJECT: ring element out of range at line 3: 25 is not in 0..24
rejected (exit 1) by PY verifier, out-of-range ring element: REJECT: ring element out of range at line 3: 25 is not in 0..24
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
