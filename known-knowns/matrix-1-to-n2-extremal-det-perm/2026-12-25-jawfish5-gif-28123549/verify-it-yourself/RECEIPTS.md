# Receipts

Real output of `bash verify-it-yourself/run_checks.sh`, run from the package folder:

```
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. compile the C verifier fresh (gcc -std=c11 -O2 -Wall -Wextra) into a temporary folder
gcc -std=c11 -O2 -Wall -Wextra verify-it-yourself/verify_glynn.c: compiled
no compiler warnings
== 3. positive checks (both verifiers)
C verifier accepts the witness:
    ACCEPT: p1 A350859(7): 7x7 matrix whose 49 entries are exactly the first 49 primes; Glynn permanent 734767410804026256 vs p1 reference permanent 706643486981929248 (strictly larger by 28123923822097008; reference = primes in the rank pattern of the A350566(7) record matrix)
PY verifier accepts the witness:
    ACCEPT: p1 A350859(7): 7x7 matrix whose 49 entries are exactly the first 49 primes; Ryser permanent 734767410804026256 vs p1 reference permanent 706643486981929248 (strictly larger by 28123923822097008; reference = primes in the rank pattern of the A350566(7) record matrix)
== 4. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection line)
copy OK (cmp identical, before mutations): witness
copy OK (cmp identical, before mutations): C verifier source
copy OK (cmp identical, before mutations): Python verifier
mutations verified: (a) row 1, column 2 changed from 17 to 193 only; (b) row 7, column 7 changed from 227 to 228 only; (c) only the last row removed; (d) reference matrix written from the A350566 rank pattern
-- (a) wrong multiset (row 1, column 2: 17 replaced by 193, which already occurs)
rejected (exit 1) by C verifier, wrong multiset: REJECT: entries are not exactly the first 49 primes: prime 17 occurs 0 times
rejected (exit 1) by PY verifier, wrong multiset: REJECT: entries are not exactly the first 49 primes: prime 17 occurs 0 times
-- (b) non-prime entry (row 7, column 7: 227 replaced by 228)
rejected (exit 1) by C verifier, non-prime entry: REJECT: entry 228 at row 7, column 7 is not one of the first 49 primes
rejected (exit 1) by PY verifier, non-prime entry: REJECT: entry 228 at row 7, column 7 is not one of the first 49 primes
-- (c) wrong dimensions (last row dropped)
rejected (exit 1) by C verifier, wrong dimensions: REJECT: wrong dimensions: expected 7 rows of 7 entries, found 6 rows
rejected (exit 1) by PY verifier, wrong dimensions: REJECT: wrong dimensions: expected 7 rows of 7 entries, found 6 rows
-- (d) valid 49-prime matrix that only ties the reference (the p1 reference matrix itself)
rejected (exit 1) by C verifier, reference tie: REJECT: witness permanent 706643486981929248 is not strictly larger than the p1 reference permanent 706643486981929248 (reference: primes in the rank pattern of the A350566(7) record matrix)
rejected (exit 1) by PY verifier, reference tie: REJECT: witness permanent 706643486981929248 is not strictly larger than the p1 reference permanent 706643486981929248 (reference: primes in the rank pattern of the A350566(7) record matrix)
-- usage errors exit 2, distinct from a mathematical rejection (exit 1)
usage error exits 2 in both verifiers
copy OK (cmp identical, after mutations): witness
copy OK (cmp identical, after mutations): C verifier source
copy OK (cmp identical, after mutations): Python verifier
negative controls: every control rejected by both verifiers, each with exit 1 and its exact mathematical rejection line
== 5. package left clean
no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file in the package
SHA256SUMS: still all OK after the checks
PASS
```
