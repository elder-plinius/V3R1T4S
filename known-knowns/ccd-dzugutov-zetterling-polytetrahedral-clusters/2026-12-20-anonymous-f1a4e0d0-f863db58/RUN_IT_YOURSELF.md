# Run it yourself

From this folder, use Python 3 with NumPy. To select an interpreter, set `V3R1T4S_PYTHON` to its executable path:

    sh verify-it-yourself/run_checks.sh

Expected output (real output in verify-it-yourself/RECEIPTS.md): energy -616.7714560237, margin -3.268722,
6 zero modes, 0 negative modes, lambda7 5.43. Last line: PASS.

To check the missing-dependency path, use a fresh environment without NumPy:

    bare=$(mktemp -d)
    python3 -m venv --without-pip "$bare"
    unset PYTHONPATH
    V3R1T4S_PYTHON="$bare/bin/python3" sh verify-it-yourself/run_checks.sh
    echo "$?"

Expect energy, gradient norm and margin, then `INCOMPLETE` and `FAIL` (exit 2).
Without the Hessian these diagnostics cannot establish a local minimum.

Motif (numpy, scipy): `python3 how-we-built-it/align_crystal.py object/mdz_231.xyz sigma` prints 202 of 231 atoms;
`python3 how-we-built-it/tile_id.py object/mdz_231.xyz` prints 1 triangle and 1 square. With A15, align_crystal.py finds only 84 atoms; a better
search finds 155 (panel/reproduce.md).

Rebuild the object (a C compiler):
1. `cc -O3 -ffast-math -march=native -o dls how-we-built-it/dls.c -lm`
2. `./dls 231 200 341 out_231 how-we-built-it/parent_230.pts`. parent_230.pts is our own state one atom smaller, found by the same search;
   our run used it together with other parents (log: how-we-built-it/dls_231_log.txt).
   From scratch: tiling.py carves the starting clusters (it expects dz.py and the compiled dz.c in RUN/lib for any folder RUN), dls.c
   searches from them at N 228..234, and mkmerge.py writes the job lines that pool the results for the next round.
3. `finalize.py out_231 mdz_231.xyz certificate.json` polishes in 30-digit mpmath.
The search is stochastic and time-limited. The object file, not the search, is what is checked.
