# Skeptic 1 — Reproducibility Audit (`reproduce.md`, `n = 81`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 81`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=81`
- `command_checked`: `sh verify-it-yourself/run_checks.sh`
- `negative_control_checked`: `python3 verify-it-yourself/verify.py --duplicate-row`

## Audit Findings

1. **Zero-Dependency Standard-Library Execution + SymPy Cross-Check:** `sh verify-it-yourself/run_checks.sh` verifies `object/M081.txt` (`sha256: dd273876558a6ffc46574e3e80643bea34597a84151e31d07b76cd15c2adefaf`) alone using Python 3 standard library modules (plus `sympy.Matrix.det(method="bareiss")` automatically when SymPy is installed) and terminates with `PASS` and exit code `0`.
2. **Triple-Engine Exact Determinant Agreement:** Fraction-free Bareiss elimination on Python `int`, 14-prime 61-bit CRT modular elimination, and SymPy Bareiss elimination agree digit-for-digit on `|det(X)| = 132922799578491587290380706028034457600000000000000000000000000000000000000000` and `D_norm = 200 * 20^39 = 109951162777600000000000000000000000000000000000000000`.
3. **Algebraic Core Reconstruction:** `verify.py` and `how-we-built-it/reconstruct_n081.py` reconstruct `object/M081.txt` bit-for-bit from `generator_params` (`hadamard_core_os1`) and confirm exact Hadamard orthogonality `H H^T = 80 I_80`.
4. **Duplicate-Row & Corruption Rejection:** Both the duplicate-row negative control (`row 1 := row 0`, `det = 0`, run automatically inside `run_checks.sh` and via `--duplicate-row` / `--matrix`) and single-digit corruption of `object/record_n081.json` exit with status `1` and final line `FAIL`.

pass: true
