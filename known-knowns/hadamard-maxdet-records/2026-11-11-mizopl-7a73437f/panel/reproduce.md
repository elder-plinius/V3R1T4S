# Skeptic 1 — Reproducibility Audit (`reproduce.md`, `n = 101`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 101`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=101`
- `command_checked`: `sh verify-it-yourself/run_checks.sh`
- `negative_control_checked`: `python3 verify-it-yourself/verify.py --duplicate-row`

## Audit Findings

1. **Zero-Dependency Standard-Library Execution + SymPy Cross-Check:** `sh verify-it-yourself/run_checks.sh` verifies `object/M101.txt` (`sha256: 7a73437f328d439894c0371878c17a9e83e0a93b2c04e0fdf90d8fbb8effc8b4`) alone using Python 3 standard library modules (plus `sympy.Matrix.det(method="bareiss")` automatically when SymPy is installed) and terminates with `PASS` and exit code `0`.
2. **Triple-Engine Exact Determinant Agreement:** Fraction-free Bareiss elimination on Python `int`, 14-prime 61-bit CRT modular elimination, and SymPy Bareiss elimination agree digit-for-digit on `|det(X)| = 122016000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000` and `D_norm = 7626 * 25^48 = 96253652211446976449117472621544444599805956386262550950050354003906250`.
3. **Algebraic Core Reconstruction:** `verify.py` and `how-we-built-it/reconstruct_n101.py` reconstruct `object/M101.txt` bit-for-bit from `generator_params` (`hadamard_core_os2`) and confirm exact Hadamard orthogonality `H H^T = 100 I_100`.
4. **Duplicate-Row & Corruption Rejection:** Both the duplicate-row negative control (`row 1 := row 0`, `det = 0`, run automatically inside `run_checks.sh` and via `--duplicate-row` / `--matrix`) and single-digit corruption of `object/record_n101.json` exit with status `1` and final line `FAIL`.

pass: true
