# Skeptic 1 — Reproducibility Audit (`reproduce.md`, `n = 105`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 105`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=105`
- `command_checked`: `sh verify-it-yourself/run_checks.sh`
- `negative_control_checked`: `python3 verify-it-yourself/verify.py --duplicate-row`

## Audit Findings

1. **Zero-Dependency Standard-Library Execution + SymPy Cross-Check:** `sh verify-it-yourself/run_checks.sh` verifies `object/M105.txt` (`sha256: c6c7e3d360076fdccb389c5c77f4512d5035fbdbc6f4773178f4609370c69e4d`) alone using Python 3 standard library modules (plus `sympy.Matrix.det(method="bareiss")` automatically when SymPy is installed) and terminates with `PASS` and exit code `0`.
2. **Triple-Engine Exact Determinant Agreement:** Fraction-free Bareiss elimination on Python `int`, 14-prime 61-bit CRT modular elimination, and SymPy Bareiss elimination agree digit-for-digit on `|det(X)| = 8429094983353772484303926089831507682561099774414778762141688534263471785381653621678842121113444556996608` and `D_norm = 7413 * 26^50 = 415586468672646649836878426545094933992421758510370836431909484174705164288`.
3. **Algebraic Core Reconstruction:** `verify.py` and `how-we-built-it/reconstruct_n105.py` reconstruct `object/M105.txt` bit-for-bit from `generator_params` (`gs_os1`) and confirm exact Hadamard orthogonality `H H^T = 104 I_104`.
4. **Duplicate-Row & Corruption Rejection:** Both the duplicate-row negative control (`row 1 := row 0`, `det = 0`, run automatically inside `run_checks.sh` and via `--duplicate-row` / `--matrix`) and single-digit corruption of `object/record_n105.json` exit with status `1` and final line `FAIL`.

pass: true
