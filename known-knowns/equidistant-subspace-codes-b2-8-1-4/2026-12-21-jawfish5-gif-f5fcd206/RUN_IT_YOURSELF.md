# Run it yourself

From the package folder, in a fresh shell (needs sh, python3 and sha256sum; gcc for the rebuild step):

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`. Observed: about 5 seconds on one core.

What it does:
1. `sha256sum -c SHA256SUMS`.
2. `python3 verify-it-yourself/verify_code.py object/p1_record_76.json 10 5 1`. It checks that every matrix is binary, has the stated size and rank, that the 76 subspaces are distinct (by RREF), and that every pair meets in dimension exactly 1, both by rank([U; V]) = 9 and by explicit span intersection.
3. `python3 verify-it-yourself/independent_check.py`: a second checker written with explicit 0/1 matrix elimination and vector-set intersection; it also checks that the code is not a sunflower and checks the recorded sha256 of the object.
4. Negative control: one entry of the object is flipped in a temporary copy, and both checkers must reject it.
5. If gcc is present: rebuilds how-we-built-it/code/hunt_p1_c15.c, runs it, and checks that the code it writes equals object/p1_record_76.json as a set of subspaces.

## Check the object directly

    python3 verify-it-yourself/verify_code.py object/p1_record_76.json 10 5 1

## Rebuild the object

See how-we-built-it/BUILD.md. Create an empty folder named out before running a search program, because the programs write their results there.
