# Run it yourself

From this folder, use Python 3 with NumPy. To select an interpreter, set `V3R1T4S_PYTHON` to its executable path:

    sh verify-it-yourself/run_checks.sh

Expected output (real output in verify-it-yourself/RECEIPTS.md): energy -658.3523668105, margin -3.951626,
6 zero modes, 0 negative modes. Last line: PASS.

To check the missing-dependency path, use a fresh environment without NumPy:

    bare=$(mktemp -d)
    python3 -m venv --without-pip "$bare"
    unset PYTHONPATH
    V3R1T4S_PYTHON="$bare/bin/python3" sh verify-it-yourself/run_checks.sh
    echo "$?"

Expect energy, gradient norm and margin, then `INCOMPLETE` and `FAIL` (exit 2).
Without the Hessian these diagnostics cannot establish a local minimum.

Motif (numpy, scipy): `python3 how-we-built-it/align_crystal.py object/mdz_246.xyz A15` prints 225 of 246 atoms;
`python3 how-we-built-it/tile_id.py object/mdz_246.xyz` prints 4 squares and 0 triangles.

Rebuild (a C compiler): `cc -O3 -o dls how-we-built-it/dls.c -lm`; tiling.py carves starting clusters from random square-triangle
tilings, dls.c searches from them at N 243..247, and mkmerge3.py writes the job lines that pool results for the next round;
finalize.py polishes in 30-digit mpmath. The search is stochastic and time-limited. The object file, not the search, is what is checked.
