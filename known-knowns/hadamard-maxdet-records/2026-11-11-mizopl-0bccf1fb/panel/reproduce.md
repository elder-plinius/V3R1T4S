# Skeptic 1 — Reproducibility Audit (`reproduce.md`, `n = 97`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 97`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=97`
- `command_checked`: `sh verify-it-yourself/run_checks.sh`
- `negative_control_checked`: `python3 verify-it-yourself/verify.py --duplicate-row`

## Audit Findings

1. **Zero-Dependency Standard-Library Execution + SymPy Cross-Check:** `sh verify-it-yourself/run_checks.sh` verifies `object/M097.txt` (`sha256: 0bccf1fb933a82ae4e0ed717679d578e67556b7db88d19640826f6c3f4589c4d`) alone using Python 3 standard library modules (plus `sympy.Matrix.det(method="bareiss")` automatically when SymPy is installed) and terminates with `PASS` and exit code `0`.
2. **Triple-Engine Exact Determinant Agreement:** Fraction-free Bareiss elimination on Python `int`, 14-prime 61-bit CRT modular elimination, and SymPy Bareiss elimination agree digit-for-digit on `|det(X)| = 1550286164000026966392287044125875583948304575193355796425833933583652704680402994101690350698496` and `D_norm = 264 * 24^47 = 19567362346954739787889491529942914989397484892035814330433521319936`.
3. **Algebraic Core Reconstruction:** `verify.py` and `how-we-built-it/reconstruct_n097.py` reconstruct `object/M097.txt` bit-for-bit from `generator_params` (`gs_os1`) and confirm exact Hadamard orthogonality `H H^T = 96 I_96`.
4. **Duplicate-Row & Corruption Rejection:** Both the duplicate-row negative control (`row 1 := row 0`, `det = 0`, run automatically inside `run_checks.sh` and via `--duplicate-row` / `--matrix`) and single-digit corruption of `object/record_n097.json` exit with status `1` and final line `FAIL`.

pass: true
