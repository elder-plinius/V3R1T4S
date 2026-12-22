# Run it yourself

From this folder, use Python 3 with NumPy. To select an interpreter, set `V3R1T4S_PYTHON` to its executable path:

    sh verify-it-yourself/run_checks.sh

Expected output (real output in verify-it-yourself/RECEIPTS.md): energy -515.4437403990, margin -2.167796,
6 zero modes, 0 negative modes, lambda7 6.07. Last line: PASS.

To check the missing-dependency path, use a fresh environment without NumPy:

    bare=$(mktemp -d)
    python3 -m venv --without-pip "$bare"
    unset PYTHONPATH
    V3R1T4S_PYTHON="$bare/bin/python3" sh verify-it-yourself/run_checks.sh
    echo "$?"

Expect energy, gradient norm and margin, then `INCOMPLETE` and `FAIL` (exit 2).
Without the Hessian these diagnostics cannot establish a local minimum.

Motif (numpy, scipy): `python3 how-we-built-it/align_crystal.py object/mdz_195.xyz sigma` prints 195 of 195 atoms.

Rebuild the object (a C compiler; about 15 s of search in our run):
1. `cc -O3 -ffast-math -march=native -o dls how-we-built-it/dls.c -lm`
2. `./dls 195 200 71 out_195 how-we-built-it/parent_194_sigma_*.pts how-we-built-it/parent_195_sigma_*.pts
   how-we-built-it/parent_196_sigma_*.pts` (log of our run: how-we-built-it/dls_195_s71_log.txt). The parents are relaxed cuts
   of the bulk sigma phase made by carve.py, which expects dz.py and the compiled dz.c in RUN/lib for any folder RUN.
3. `finalize.py out_195 mdz_195.xyz certificate.json` polishes in 30-digit mpmath.
The search is stochastic and time-limited. The object file, not the search, is what is checked.
