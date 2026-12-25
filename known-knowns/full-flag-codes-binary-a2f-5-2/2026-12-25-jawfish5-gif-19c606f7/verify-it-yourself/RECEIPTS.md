# Receipts

Output of `sh verify-it-yourself/run_checks.sh` run from the package folder on 2026-12-25:

```
== 1. sha256sum -c SHA256SUMS
SHA256SUMS: all OK
== 2. compile the C verifier fresh (gcc -std=c11 -O2 -Wall -Wextra)
gcc -std=c11 -O2 -Wall -Wextra verify-it-yourself/verify_p1_c.c: compiled
no compiler warnings
== 3. positive checks on the object (both verifiers)
C verifier accepts: ACCEPT: 378 distinct full flags of F_2^6, minimum injection distance 6 >= 6, 378 >= 225, bases reproduce all flags
PY verifier accepts: ACCEPT: 378 distinct full flags of F_2^6, minimum injection distance 6 >= 6, 378 >= 225, bases reproduce all flags
== 4. tightened negative controls (both verifiers; exit status exactly 1 and the exact rejection string)
copy OK (cmp identical): masks object
copy OK (cmp identical): bases object
mutation (a) duplicate flag: only the last data line of each object file changed
mutation (b) non-subspace W1 = {0, e1, e2}: only the first entry of the last data line of the masks file changed
mutation (b2) broken nesting W1 not contained in W2: only the first entry of the last data line of the masks file changed
mutation (c) flag at injection distance 1 from flag 1: only the last data line of each object file changed
all mutations verified to change only the intended line(s)
-- (a) duplicate flag
rejected (exit 1) by C verifier, duplicate flag: REJECT: duplicate flag: lines 1 and 378 are identical
rejected (exit 1) by PY verifier, duplicate flag: REJECT: duplicate flag: lines 1 and 378 are identical
-- (b) non-subspace
rejected (exit 1) by C verifier, non-subspace: REJECT: flag 378 position 1 is not a 1-dimensional subspace
rejected (exit 1) by PY verifier, non-subspace: REJECT: flag 378 position 1 is not a 1-dimensional subspace
-- (b2) broken nesting
rejected (exit 1) by C verifier, broken nesting: REJECT: flag 378 is not nested: W1 is not contained in W2
rejected (exit 1) by PY verifier, broken nesting: REJECT: flag 378 is not nested: W1 is not contained in W2
-- (c) flag at injection distance < 6
rejected (exit 1) by C verifier, near flag: REJECT: injection distance below 6: lines 1 and 378 are at distance 1 (4 pairs below 6)
rejected (exit 1) by PY verifier, near flag: REJECT: injection distance below 6: lines 1 and 378 are at distance 1 (4 pairs below 6)
negative controls: every mutation rejected by both verifiers, each with exit 1 and its exact mathematical rejection string
== 5. package left clean
no binaries, __pycache__, *.pyc or hidden files in the package
SHA256SUMS: still all OK after the checks
PASS
```

RECEIPTS.md is itself listed in SHA256SUMS, which cannot contain its own hash; the output above was produced before RECEIPTS.md was added, and rerunning the command after regenerating SHA256SUMS reproduces it.
