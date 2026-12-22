# Honesty gate (`hadamard-maxdet-records`, `n = 89`)

- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=89`
- `status`: `CONFIRMED_SOLUTION`
- `confirmed_scope`: The explicit 89 x 89 {+1,-1} matrix in object/M089.txt (sha256 b7763b3336d5852105538221d915399dbefdec36b02b5c569bcd076af8a63ec6) establishes a new record normalized determinant D_norm = |det(X)| / 2^88 = 226 * 22^43 = 1197522589534757282462972531719218068298203193942654318542848 for order n = 89, exceeding Farmakis & Kounias 1987's literature record (220 * 22^43) by +2.7273% (also supplying an explicit archived 89 x 89 witness), verified from scratch by fraction-free Bareiss elimination, 14-prime 61-bit Chinese Remainder Theorem modular elimination, and SymPy Bareiss cross-check to lie strictly below Barba's n = 1 (mod 4) upper bound (Barba ratio 0.772145), without claiming global optimality.

## Gate notes

- Original submission date (`2026-11-11`), table fetch timestamps (`2026-11-10`), and prior-art credits are preserved from combined `PR #1053` and scoped strictly to order `n = 89` per `kit/SUBMIT.md` Section 1.
- Three independent skeptic audits (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) inspected the single-order `n = 89` package from scratch and ended `pass: true`.
- `object/M089.txt` was verified by three independent exact determinant routines (fraction-free Bareiss on Python `int`, 14-prime 61-bit CRT, and `sympy.Matrix.det(method='bareiss')`), reconstructed bit-for-bit from `generator_params` in `object/record_n089.json`, and checked against a duplicate-row negative control (`row 1 := row 0`, `det = 0 -> FAIL`).
