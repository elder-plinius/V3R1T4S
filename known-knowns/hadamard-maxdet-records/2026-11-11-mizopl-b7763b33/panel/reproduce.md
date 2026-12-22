# Skeptic 1 — Reproducibility Audit (`reproduce.md`, `n = 89`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 89`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=89`
- `command_checked`: `sh verify-it-yourself/run_checks.sh`
- `negative_control_checked`: `python3 verify-it-yourself/verify.py --duplicate-row`

## Audit Findings

1. **Zero-Dependency Standard-Library Execution + SymPy Cross-Check:** `sh verify-it-yourself/run_checks.sh` verifies `object/M089.txt` (`sha256: b7763b3336d5852105538221d915399dbefdec36b02b5c569bcd076af8a63ec6`) alone using Python 3 standard library modules (plus `sympy.Matrix.det(method="bareiss")` automatically when SymPy is installed) and terminates with `PASS` and exit code `0`.
2. **Triple-Engine Exact Determinant Agreement:** Fraction-free Bareiss elimination on Python `int`, 14-prime 61-bit CRT modular elimination, and SymPy Bareiss elimination agree digit-for-digit on `|det(X)| = 370615290383446936976771591700776302774488863812835830900220613338030951910109754687488` and `D_norm = 226 * 22^43 = 1197522589534757282462972531719218068298203193942654318542848`.
3. **Algebraic Core Reconstruction:** `verify.py` and `how-we-built-it/reconstruct_n089.py` reconstruct `object/M089.txt` bit-for-bit from `generator_params` (`hadamard_core_os1`) and confirm exact Hadamard orthogonality `H H^T = 88 I_88`.
4. **Duplicate-Row & Corruption Rejection:** Both the duplicate-row negative control (`row 1 := row 0`, `det = 0`, run automatically inside `run_checks.sh` and via `--duplicate-row` / `--matrix`) and single-digit corruption of `object/record_n089.json` exit with status `1` and final line `FAIL`.

pass: true
