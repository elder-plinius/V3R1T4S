# Skeptic 1 — Reproducibility Audit (`reproduce.md`, `n = 109`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 109`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=109`
- `command_checked`: `sh verify-it-yourself/run_checks.sh`
- `negative_control_checked`: `python3 verify-it-yourself/verify.py --duplicate-row`

## Audit Findings

1. **Zero-Dependency Standard-Library Execution + SymPy Cross-Check:** `sh verify-it-yourself/run_checks.sh` verifies `object/M109.txt` (`sha256: 1fccabd94b96c84918d52a1b7d1f19073c5e9a096fc63bf93d7896d683926e7a`) alone using Python 3 standard library modules (plus `sympy.Matrix.det(method="bareiss")` automatically when SymPy is installed) and terminates with `PASS` and exit code `0`.
2. **Triple-Engine Exact Determinant Agreement:** Fraction-free Bareiss elimination on Python `int`, 14-prime 61-bit CRT modular elimination, and SymPy Bareiss elimination agree digit-for-digit on `|det(X)| = 730259997904026284480379951836957921850718418005115118400622482323145048604454725343586514223860265351766867968` and `D_norm = 309 * 27^53 = 2250287355442438900295757619807994219684406160806013443723720866712282032585703`.
3. **Algebraic Core Reconstruction:** `verify.py` and `how-we-built-it/reconstruct_n109.py` reconstruct `object/M109.txt` bit-for-bit from `generator_params` (`gs_os1`) and confirm exact Hadamard orthogonality `H H^T = 108 I_108`.
4. **Duplicate-Row & Corruption Rejection:** Both the duplicate-row negative control (`row 1 := row 0`, `det = 0`, run automatically inside `run_checks.sh` and via `--duplicate-row` / `--matrix`) and single-digit corruption of `object/record_n109.json` exit with status `1` and final line `FAIL`.

pass: true
