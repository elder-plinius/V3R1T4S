# Run it yourself

From this folder, in a fresh shell (with NumPy installed, or `V3R1T4S_PYTHON` pointing at a Python 3 environment with NumPy):

    sh verify-it-yourself/run_checks.sh

Expected output (real output in `verify-it-yourself/RECEIPTS.md`): energy `-593.9241448883`, margin `-3.405897`, 6 zero modes, 0 negative modes. Last line: `PASS`.
Without NumPy, the script prints the scalar diagnostics (`energy`, `gradient_norm`, `table`, `margin`) followed by `INCOMPLETE: NumPy unavailable; Hessian not checked` and `FAIL` (exit 2).

Motif (`numpy`, `scipy`):
- `python3 how-we-built-it/align_crystal.py object/mdz_223.xyz A15` (prints `190 of 223 atoms`)
- `python3 how-we-built-it/tile_id.py object/mdz_223.xyz` (prints `6` columns, `7` edges, `2` squares, `0` triangles)
- `python3 how-we-built-it/motif.py object/mdz_223.xyz` (prints `Z12 47 Z13 0 Z14 47 Z15 8 Z16 0 | Rg 2.987`)

Rebuild (`cc`, `mpmath`): compile `cc -O3 -o dls how-we-built-it/dls.c -lm`, run `dls` from bulk A15/sigma carves and square-triangle tiling pools (2026-12-19/20), then polish with `how-we-built-it/certify.py` in 30-digit `mpmath`. The search is stochastic and time-limited; the object file is what is verified.
