# Run it yourself

From the package folder, in a fresh shell (needs sh, python3 and sha256sum; gcc for the rebuild step):

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`. Observed: about 10 seconds on one core.

What it does:
1. `sha256sum -c SHA256SUMS`.
2. `python3 verify-it-yourself/verify_code.py <file>` on object/best_record_57.json and the positive controls how-we-built-it/controls/best_code_40.json and kurz_lifted_32.json. It checks that every matrix is binary, has the stated size and rank, that the subspaces are distinct (by RREF), and that every pair meets in dimension exactly 1, both by rank([U; V]) = 7 and by explicit span intersection.
3. `python3 verify-it-yourself/independent_check.py`: a second checker written with explicit 0/1 matrix elimination and vector-set intersection; it also checks the recorded sha256 of the object.
4. `python3 verify-it-yourself/check_maximality.py`: enumerates all 200787 4-subspaces of F_2^8 and checks that none outside the 57-member code meets all 57 members in dimension exactly 1.
5. Negative control: one entry of the object is flipped in a temporary copy, and both checkers must reject it.
6. If gcc is present: rebuilds how-we-built-it/code/hunt_orbits_full.c, runs it, and checks that the code it writes equals object/best_record_57.json as a set of subspaces.

## Check the object directly

    python3 verify-it-yourself/verify_code.py object/best_record_57.json

## Rebuild the object

See how-we-built-it/BUILD.md. Create an empty folder named out before running a search program, because the programs write their results there.
