# RECEIPTS.md: real output of sh verify-it-yourself/run_checks.sh

Run from the package folder, 2026-12-25T12:37:54Z (UTC), exit status 0.

```
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. compile the C verifier fresh (gcc -O2)
gcc -O2 verify-it-yourself/verify_c.c: compiled
== 3. positive checks on the witness (both verifiers, strict > 1497)
C verifier accepts the witness: C verifier: n=22 latin=yes intercalates=1551 record=1497 upper_bound=2541
PY verifier accepts the witness: Python verifier: n=22 latin=yes intercalates=1551 record=1497 upper_bound=2541
C verifier: standing baseline is Latin with 1497 intercalates: C verifier: n=22 latin=yes intercalates=1497 record=0 upper_bound=2541
PY verifier: standing baseline is Latin with 1497 intercalates: Python verifier: n=22 latin=yes intercalates=1497 record=0 upper_bound=2541
== 4. tightened negative controls (both verifiers; exit status exactly 1 and the specific rejection message)
copy OK: witness
copy OK: standing baseline square
copy OK: C verifier source
copy OK: Python verifier
mutations verified: row swap, single-cell corruption
-- (a) non-Latin row swap (first two entries of row 0 exchanged)
rejected (exit 1) by C verifier, row swap: REJECT: column 0 repeats symbol 1
rejected (exit 1) by PY verifier, row swap: REJECT: column 0 is not a permutation of 0..21
-- (b) single-cell corruption (entry (5,7) changed from 11 to 12, which row 5 already holds)
rejected (exit 1) by C verifier, single-cell corruption: REJECT: row 5 repeats symbol 12
rejected (exit 1) by PY verifier, single-cell corruption: REJECT: row 5 is not a permutation of 0..21
-- standing baseline square (1497 intercalates) must fail the strict > 1497 test
rejected (exit 1) by C verifier, standing baseline: REJECT: intercalate count 1497 does not strictly exceed record 1497
rejected (exit 1) by PY verifier, standing baseline: REJECT: intercalate count 1497 does not strictly exceed record 1497
-- witness tested against its own count 1551 must fail the strict > 1551 test
rejected (exit 1) by C verifier, witness vs own count: REJECT: intercalate count 1551 does not strictly exceed record 1551
rejected (exit 1) by PY verifier, witness vs own count: REJECT: intercalate count 1551 does not strictly exceed record 1551
-- witness copy with a missing record argument must not be mistaken for a rejection: usage errors exit 2
usage error exits 2 (distinct from a mathematical rejection, exit 1)
negative controls: every control rejected by both verifiers, each with exit 1 and its specific mathematical rejection
== 5. package left clean
no __pycache__, *.pyc or compiled binary in the package
SHA256SUMS: still all OK after the checks
PASS
```

RECEIPTS.md is itself listed in SHA256SUMS, which cannot contain its own hash; the output above was produced after RECEIPTS.md was added and SHA256SUMS regenerated, and rerunning the command reproduces it.
