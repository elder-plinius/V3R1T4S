# Honesty gate (`hadamard-maxdet-records`, `n = 97`)

- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=97`
- `status`: `CONFIRMED_SOLUTION`
- `confirmed_scope`: The explicit 97 x 97 {+1,-1} matrix in object/M097.txt (sha256 0bccf1fb933a82ae4e0ed717679d578e67556b7db88d19640826f6c3f4589c4d) establishes a new record normalized determinant D_norm = |det(X)| / 2^96 = 264 * 24^47 = 19567362346954739787889491529942914989397484892035814330433521319936 for order n = 97, exceeding Orrick & Solomon 2003/2007's literature record (256 * 24^47) by +3.1250%, verified from scratch by fraction-free Bareiss elimination, 14-prime 61-bit Chinese Remainder Theorem modular elimination, and SymPy Bareiss cross-check to lie strictly below Barba's n = 1 (mod 4) upper bound (Barba ratio 0.791797), without claiming global optimality.

## Gate notes

- Original submission date (`2026-11-11`), table fetch timestamps (`2026-11-10`), and prior-art credits are preserved from combined `PR #1053` and scoped strictly to order `n = 97` per `kit/SUBMIT.md` Section 1.
- Three independent skeptic audits (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) inspected the single-order `n = 97` package from scratch and ended `pass: true`.
- `object/M097.txt` was verified by three independent exact determinant routines (fraction-free Bareiss on Python `int`, 14-prime 61-bit CRT, and `sympy.Matrix.det(method='bareiss')`), reconstructed bit-for-bit from `generator_params` in `object/record_n097.json`, and checked against a duplicate-row negative control (`row 1 := row 0`, `det = 0 -> FAIL`).
