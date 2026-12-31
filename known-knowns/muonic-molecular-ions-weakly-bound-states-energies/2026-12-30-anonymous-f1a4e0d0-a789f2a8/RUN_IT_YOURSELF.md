# Run it yourself

From this package folder, in a fresh shell (macOS with `clang++`, or Linux with `g++` and FLINT/MPFR/GMP):

    python3 -m venv venv && venv/bin/pip install python-flint==0.9.0
    V3R1T4S_PYTHON=venv/bin/python sh verify-it-yourself/run_checks.sh

The script joins the split object files (`basis.part1..3.txt`, `vector_second.part1..2.txt`), checks all three SHA-256 digests, builds `verify-it-yourself/cert.cpp` against FLINT, MPFR, and GMP, and runs:

    cert basis.txt vector_second.txt vector_first.txt -0.4819915265298649455 -1e-19 768 512 8 -0.4820

Expected output (see `verify-it-yourself/RECEIPTS.md`):
- `upper end of U - BAR = -3.183856e-16  (must be <= TOL) OK`
- `Cholesky of D B D - c I completed with positive pivots: B positive definite (certified)`
- `CERTIFIED: tau <= second root <= U <= BAR + TOL  (BAR -0.4819915265298649455, TOL -1e-19)`
- `PASS`

Rebuild the object from scratch (see `how-we-built-it/COMMANDS.md`):
- **Basis (`basis.txt`)**: scale every `"n"` in `object/boxes.json` by `6`, set `"prec": 448`, and run `python3 how-we-built-it/mkbasis.py` (reproduces `sha256 a789f2a83d299134a001fb62bcbb494a9bcb30d0fc832db7b869c943f44104c9` bit-for-bit).
- **Vectors (`vector_second.txt`, `vector_first.txt`)**: compile `how-we-built-it/engine2.cpp` against GMP (`-lgmpxx -lgmp`), run `NT=8 PREC=448 ./engine2 basis.txt eig -0.4820 8 vector_second.txt` (~33 min, 9.65 GB RAM), and for `vector_first.txt` run `engine2` at `x2` (`N = 3,200`, `sigma = -0.5232`, ~95 s, 1.08 GB RAM) and zero-pad each box's `2*n` entries into the `6*n` slots of `basis.txt`.
