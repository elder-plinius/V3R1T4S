# Honesty gate (`hadamard-maxdet-records`, `n = 117`)

- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=117`
- `status`: `CONFIRMED_SOLUTION`
- `confirmed_scope`: The explicit 117 x 117 {+1,-1} matrix in object/M117.txt (sha256 42f95ed8b8e5f4e621f80d9cf82e3b092a02ab210f6dc649ccc18f09e14e35f9) establishes a new record normalized determinant D_norm = |det(X)| / 2^116 = 335 * 29^57 = 76160657954499973539057578092053129947262150826797050046488183822315692905877125578515 for order n = 117, exceeding Rokicki 2005's literature record (7.2315e+85 (Rokicki 2005)) by +5.3179%; also exceeds earlier open V3R1T4S PR #541 (325 * 29^57, +3.0769%), verified from scratch by fraction-free Bareiss elimination, 14-prime 61-bit Chinese Remainder Theorem modular elimination, and SymPy Bareiss cross-check to lie strictly below Barba's n = 1 (mod 4) upper bound (Barba ratio 0.756779), without claiming global optimality.

## Gate notes

- Original submission date (`2026-11-11`), table fetch timestamps (`2026-11-10`), and prior-art credits are preserved from combined `PR #1053` and scoped strictly to order `n = 117` per `kit/SUBMIT.md` Section 1.
- Three independent skeptic audits (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) inspected the single-order `n = 117` package from scratch and ended `pass: true`.
- `object/M117.txt` was verified by three independent exact determinant routines (fraction-free Bareiss on Python `int`, 14-prime 61-bit CRT, and `sympy.Matrix.det(method='bareiss')`), reconstructed bit-for-bit from `generator_params` in `object/record_n117.json`, and checked against a duplicate-row negative control (`row 1 := row 0`, `det = 0 -> FAIL`).
