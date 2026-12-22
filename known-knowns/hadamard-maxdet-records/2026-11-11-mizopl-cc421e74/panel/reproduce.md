# Skeptic 1 — Reproducibility Audit (`reproduce.md`, `n = 93`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 93`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=93`
- `command_checked`: `sh verify-it-yourself/run_checks.sh`
- `negative_control_checked`: `python3 verify-it-yourself/verify.py --duplicate-row`

## Audit Findings

1. **Zero-Dependency Standard-Library Execution + SymPy Cross-Check:** `sh verify-it-yourself/run_checks.sh` verifies `object/M093.txt` (`sha256: cc421e742b8cbab33385f5a449fa77b6162eba44a4901457af757e3722461c1e`) alone using Python 3 standard library modules (plus `sympy.Matrix.det(method="bareiss")` automatically when SymPy is installed) and terminates with `PASS` and exit code `0`.
2. **Triple-Engine Exact Determinant Agreement:** Fraction-free Bareiss elimination on Python `int`, 14-prime 61-bit CRT modular elimination, and SymPy Bareiss elimination agree digit-for-digit on `|det(X)| = 22809643389122780653067458747677879188199120265096509534407725585040482272836039042666594304` and `D_norm = 243 * 23^45 = 4606370798518237278290690918326366313156707348438105527266240949`.
3. **Algebraic Core Reconstruction:** `verify.py` and `how-we-built-it/reconstruct_n093.py` reconstruct `object/M093.txt` bit-for-bit from `generator_params` (`gs_os1`) and confirm exact Hadamard orthogonality `H H^T = 92 I_92`.
4. **Duplicate-Row & Corruption Rejection:** Both the duplicate-row negative control (`row 1 := row 0`, `det = 0`, run automatically inside `run_checks.sh` and via `--duplicate-row` / `--matrix`) and single-digit corruption of `object/record_n093.json` exit with status `1` and final line `FAIL`.

pass: true
