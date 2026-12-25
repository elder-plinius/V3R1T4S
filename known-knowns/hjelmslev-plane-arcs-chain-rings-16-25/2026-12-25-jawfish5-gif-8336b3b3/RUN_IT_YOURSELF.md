# Run it yourself

From the package folder, in a fresh shell (needs sh or bash, gcc, python3 and sha256sum):

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS, exit status 0. It takes a few seconds on one core. The full observed output is in verify-it-yourself/RECEIPTS.md.

What it does:
1. sha256sum -c SHA256SUMS over the whole package.
2. Compiles verify-it-yourself/verify_arc.c fresh with gcc -O2 -Wall -Wextra into a temporary folder created with mktemp -d and removed on exit, so no binary stays in the package, and fails if the compiler prints a warning.
3. Positive checks: the C verifier and the independent pure-Python verifier verify-it-yourself/verify_arc.py are each run on object/Z25_n23_k567_coords.txt; both must exit 0 and print "ACCEPT: (567,23)-arc of PHG(2,Z25): 567 distinct canonical points, max_on_line=23 <= 23 over all 775 lines, and k=567 > 565 (live lower bound, arXiv:2409.02099 Table 6)".
4. Tightened negative controls, each on both verifiers. Every copy into the temporary folder is checked with cmp before the mutations and again after them, every mutation is checked to change only the intended lines, and every rejection must exit with status exactly 1 and print the exact mathematical rejection line:
   - (a) duplicate point: a copy of the first point (file line 2) is appended;
   - (b) non-canonical point: file line 2 is replaced by a right multiple of that point whose leftmost unit coordinate is not 1; and (b2) non-free point: file line 2 is replaced by 0 0 0;
   - (c) added point: one canonical point outside the arc is appended, and some line then contains 24 arc points;
   - (d) truncated arc: only the first 565 points are kept, so k = 565 is not strictly greater than the live lower bound 565;
   - (e) out-of-range ring element: one coordinate of file line 3 is replaced by 25; and malformed line: the third coordinate of file line 3 is removed.
   A missing file argument is a usage error and exits 2, distinct from a mathematical rejection.
5. Checks that no __pycache__, *.pyc, compiled binary, .DS_Store or hidden file was left in the package, and that SHA256SUMS still matches.

## Check the object directly

    mkdir build && gcc -O2 -Wall -Wextra verify-it-yourself/verify_arc.c -o build/verify_arc && build/verify_arc object/Z25_n23_k567_coords.txt
    python3 verify-it-yourself/verify_arc.py object/Z25_n23_k567_coords.txt

Each prints the ring axiom checks, the point and line counts, the maximum number of arc points on a line, and "ACCEPT: (567,23)-arc of PHG(2,Z25): 567 distinct canonical points, max_on_line=23 <= 23 over all 775 lines, and k=567 > 565 (live lower bound, arXiv:2409.02099 Table 6)", and exits 0. Delete the build folder afterwards so the package stays free of binaries.

## Rebuild the object

See how-we-built-it/BUILD.md. The claim rests on the object file itself, which the verifiers check directly.
