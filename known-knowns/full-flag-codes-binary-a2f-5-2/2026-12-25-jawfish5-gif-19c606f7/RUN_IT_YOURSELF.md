# Run it yourself

From the package folder, in a fresh shell (needs sh, gcc, python3 and sha256sum):

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`. It takes a few seconds on one core. The full observed output is in verify-it-yourself/RECEIPTS.md.

What it does:
1. `sha256sum -c SHA256SUMS` over the whole package.
2. Compiles verify-it-yourself/verify_p1_c.c fresh with `gcc -std=c11 -O2 -Wall -Wextra` into a temporary folder and fails on any compiler warning.
3. Positive check: the C verifier and the independent Python verifier verify-it-yourself/verify_p1_py.py are each run on `object/p1_solution_378.txt object/p1_solution_378_bases.txt`; both must exit 0 and print `ACCEPT: 378 distinct full flags of F_2^6, minimum injection distance 6 >= 6, 378 >= 225, bases reproduce all flags`.
4. Tightened negative controls, each on both verifiers. The copies of both object files into the temporary folder are checked with cmp, every mutation is checked to change only the intended line(s), and every rejection must exit with status exactly 1 and print the exact mathematical rejection string:
   - (a) duplicate flag: the last flag and its bases line are replaced by copies of the first;
   - (b) non-subspace: the W1 mask of the last flag is replaced by 7 = {0, e1, e2}, which is not a subspace;
   - (b2) broken nesting: the W1 of the last flag is replaced by a 1-space not contained in its W2;
   - (c) flag at injection distance below 6: the last flag is replaced by the first flag with its W1 changed to another 1-space inside its W2 (distance 1), with matching bases.
5. Checks that no binaries, __pycache__, *.pyc or hidden files were left in the package, and that SHA256SUMS still matches.

## Check the object directly

    mkdir build && gcc -std=c11 -O2 -Wall -Wextra verify-it-yourself/verify_p1_c.c -o build/verify_p1_c && build/verify_p1_c object/p1_solution_378.txt object/p1_solution_378_bases.txt
    PYTHONDONTWRITEBYTECODE=1 python3 verify-it-yourself/verify_p1_py.py object/p1_solution_378.txt object/p1_solution_378_bases.txt

Each prints the ACCEPT line above and exits 0. Delete the build folder afterwards so the package stays free of binaries.

## Rebuild the object

See how-we-built-it/BUILD.md. The solver is deterministic and reproduces both object files byte-for-byte in about 55 seconds.
