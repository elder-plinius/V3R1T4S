# Skeptic 1 — Reproducibility Audit (`reproduce.md`, `n = 117`)

- `context`: `fresh independent skeptic review initialized from clean single-order package directory for n = 117`
- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=117`
- `command_checked`: `sh verify-it-yourself/run_checks.sh`
- `negative_control_checked`: `python3 verify-it-yourself/verify.py --duplicate-row`

## Audit Findings

1. **Zero-Dependency Standard-Library Execution + SymPy Cross-Check:** `sh verify-it-yourself/run_checks.sh` verifies `object/M117.txt` (`sha256: 42f95ed8b8e5f4e621f80d9cf82e3b092a02ab210f6dc649ccc18f09e14e35f9`) alone using Python 3 standard library modules (plus `sympy.Matrix.det(method="bareiss")` automatically when SymPy is installed) and terminates with `PASS` and exit code `0`.
2. **Triple-Engine Exact Determinant Agreement:** Fraction-free Bareiss elimination on Python `int`, 14-prime 61-bit CRT modular elimination, and SymPy Bareiss elimination agree digit-for-digit on `|det(X)| = 6327179920657531898384948884132217158509653152855805321578472259386072445904987980257105340971213721643298249644221399040` and `D_norm = 335 * 29^57 = 76160657954499973539057578092053129947262150826797050046488183822315692905877125578515`.
3. **Algebraic Core Reconstruction:** `verify.py` and `how-we-built-it/reconstruct_n117.py` reconstruct `object/M117.txt` bit-for-bit from `generator_params` (`gs_os1`) and confirm exact Hadamard orthogonality `H H^T = 116 I_116`.
4. **Duplicate-Row & Corruption Rejection:** Both the duplicate-row negative control (`row 1 := row 0`, `det = 0`, run automatically inside `run_checks.sh` and via `--duplicate-row` / `--matrix`) and single-digit corruption of `object/record_n117.json` exit with status `1` and final line `FAIL`.

pass: true
