# Honesty gate (`hadamard-maxdet-records`, `n = 105`)

- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=105`
- `status`: `CONFIRMED_SOLUTION`
- `confirmed_scope`: The explicit 105 x 105 {+1,-1} matrix in object/M105.txt (sha256 c6c7e3d360076fdccb389c5c77f4512d5035fbdbc6f4773178f4609370c69e4d) establishes a new record normalized determinant D_norm = |det(X)| / 2^104 = 7413 * 26^50 = 415586468672646649836878426545094933992421758510370836431909484174705164288 for order n = 105, exceeding Rokicki 2005's literature record (3.8474e+74 (Rokicki 2005)) by +8.0164%; also exceeds earlier open V3R1T4S PR #539 (7202 * 26^50, +2.9297%), verified from scratch by fraction-free Bareiss elimination, 14-prime 61-bit Chinese Remainder Theorem modular elimination, and SymPy Bareiss cross-check to lie strictly below Barba's n = 1 (mod 4) upper bound (Barba ratio 0.758532), without claiming global optimality.

## Gate notes

- Original submission date (`2026-11-11`), table fetch timestamps (`2026-11-10`), and prior-art credits are preserved from combined `PR #1053` and scoped strictly to order `n = 105` per `kit/SUBMIT.md` Section 1.
- Three independent skeptic audits (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) inspected the single-order `n = 105` package from scratch and ended `pass: true`.
- `object/M105.txt` was verified by three independent exact determinant routines (fraction-free Bareiss on Python `int`, 14-prime 61-bit CRT, and `sympy.Matrix.det(method='bareiss')`), reconstructed bit-for-bit from `generator_params` in `object/record_n105.json`, and checked against a duplicate-row negative control (`row 1 := row 0`, `det = 0 -> FAIL`).
