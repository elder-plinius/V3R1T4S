# Run it yourself

From the package folder, in a fresh shell (needs sh, gcc, python3 and sha256sum):

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`. It takes a few seconds on one core. The full observed output is in verify-it-yourself/RECEIPTS.md.

What it does:
1. `sha256sum -c SHA256SUMS` over the whole package.
2. Compiles verify-it-yourself/verify_c.c fresh with `gcc -O2` into a temporary folder.
3. Positive checks: the C verifier and the independent Python verifier verify-it-yourself/verify_py.py are each run as `verifier object/square_n22_1551.txt 22 1497`; both must accept and print `ACCEPT: 1551 > 1497`. Both are also run on how-we-built-it/controls/baseline_a092237_n22_1497.txt (the order-22 square posted for a(22) >= 1497 in a092237_3.txt) with record 0, and must report a Latin square with 1497 intercalates.
4. Tightened negative controls, each on both verifiers. Every copy into the temporary folder is checked, every mutation is checked to change exactly the intended cells, and every rejection must exit with status exactly 1 and print that checker's specific mathematical rejection message:
   - (a) non-Latin row swap: the first two entries of row 0 of the object are exchanged;
   - (b) single-cell corruption: entry (5,7) is changed from 11 to 12, which row 5 already holds;
   - the standing baseline square (1,497 intercalates) must fail the strict > 1497 test;
   - the object tested against its own count must fail the strict > 1551 test.
   A missing record argument is a usage error and exits 2, distinct from a mathematical rejection.
5. Checks that no __pycache__, *.pyc or compiled binary was left in the package, and that SHA256SUMS still matches.

## Check the object directly

    mkdir -p build && gcc -O2 verify-it-yourself/verify_c.c -o build/verify_c && build/verify_c object/square_n22_1551.txt 22 1497
    python3 verify-it-yourself/verify_py.py object/square_n22_1551.txt 22 1497

Each prints the intercalate count and `ACCEPT: 1551 > 1497`, and exits 0. Delete the build folder afterwards so the package stays free of binaries. A fifth argument `diagonal` also requires both diagonals to be transversals (not required for this claim).

## Rebuild the object

See how-we-built-it/BUILD.md. The starting square is rebuilt deterministically from the OEIS proving list by how-we-built-it/code/reduce_prolongation.py. The local search after it is randomized, so a rerun may return a different square; any square it returns can be checked with the verifiers above.
