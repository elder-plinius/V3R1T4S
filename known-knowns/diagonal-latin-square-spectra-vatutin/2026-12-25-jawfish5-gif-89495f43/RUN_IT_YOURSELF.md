# Run it yourself

From the package folder, in a fresh shell (needs sh or bash, gcc, python3 and sha256sum):

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS, exit status 0. It takes a few seconds on one core. The full observed output is in verify-it-yourself/RECEIPTS.md.

What it does:
1. sha256sum -c SHA256SUMS over the whole package.
2. Compiles verify-it-yourself/verify_dls_intercalates.c fresh with gcc -O2 into a temporary folder created with mktemp -d and removed on exit, so no binary stays in the package.
3. Positive checks: the C verifier and the independent pure-Python verifier verify-it-yourself/verify_dls_intercalates.py are each run on object/A307163_n21.txt; both must exit 0 and print "ACCEPT: diagonal Latin square of order 21 with 7 intercalates == 7 and 7 < 11". Both are also run with --dls-only on how-we-built-it/controls/vatutin_proving_list_n21_11.txt (Vatutin's live posted n = 21 square, which must be a diagonal Latin square with 11 intercalates).
4. Tightened negative controls, each on both verifiers. Every copy into the temporary folder is checked with cmp before the mutations and again after them, every mutation is checked to change exactly the intended cells (or, for the removed row, exactly the intended line) and to break exactly the intended property, and every rejection must exit with status exactly 1 and print that checker's exact mathematical rejection line:
   - (a) row Latin violation: entries (1,0) and (2,0) of column 0 of the object are exchanged; rows 1 and 2 stop being permutations, while every column and both diagonals stay intact;
   - (b) column Latin violation: entries (0,1) and (0,2) of row 0 of the object are exchanged; columns 1 and 2 stop being permutations, while every row and both diagonals stay intact;
   - (c) main-diagonal violation: a row cycle switch between rows 0 and 1; the result is still Latin and its anti-diagonal is still a transversal, but the main diagonal is not;
   - (d) anti-diagonal violation: the intercalate switch on rows 3, 9 and columns 8, 11; the result is still Latin and its main diagonal is still a transversal, but the anti-diagonal is not;
   - (e) Vatutin's live baseline square for n = 21 (11 intercalates), a valid diagonal Latin square, checked against --expect 7;
   - (e2) the object checked against --bar 7, which it does not strictly beat;
   - (f) out-of-range symbol: entry (4,9) replaced by 21; and wrong dimension: the last row removed (20 rows).
   A missing file argument is a usage error and exits 2, distinct from a mathematical rejection.
5. Checks that no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file was left in the package, and that SHA256SUMS still matches.

## Check the object directly

    mkdir build && gcc -O2 verify-it-yourself/verify_dls_intercalates.c -o build/verify_dls_intercalates && build/verify_dls_intercalates object/A307163_n21.txt
    python3 verify-it-yourself/verify_dls_intercalates.py object/A307163_n21.txt

Each prints the checks and "ACCEPT: diagonal Latin square of order 21 with 7 intercalates == 7 and 7 < 11", and exits 0. Options: --expect K (default 7), --bar B (default 11), --dls-only (validate the diagonal Latin square and report its count). Recount Vatutin's live baseline square with --dls-only. Delete the build folder afterwards so the package stays free of binaries.

## Rebuild the object

See how-we-built-it/BUILD.md. Rerunning the recorded seed 2108 from Vatutin's posted n = 21 square with the recorded 12-second limit reproduced object/A307163_n21.txt byte for byte, but a 45-second rerun continued to 6 intercalates; the stopping point depends on wall-clock speed. The object file itself is what the verifiers check.
