# Honesty gate (`hadamard-maxdet-records`, `n = 81`)

- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=81`
- `status`: `CONFIRMED_SOLUTION`
- `confirmed_scope`: The explicit 81 x 81 {+1,-1} matrix in object/M081.txt (sha256 dd273876558a6ffc46574e3e80643bea34597a84151e31d07b76cd15c2adefaf) establishes a new record normalized determinant D_norm = |det(X)| / 2^80 = 200 * 20^39 = 109951162777600000000000000000000000000000000000000000 for order n = 81, exceeding Farmakis & Kounias 1987's literature record (196 * 20^39) by +2.0408%, verified from scratch by fraction-free Bareiss elimination, 14-prime 61-bit Chinese Remainder Theorem modular elimination, and SymPy Bareiss cross-check to lie strictly below Barba's n = 1 (mod 4) upper bound (Barba ratio 0.788110), without claiming global optimality.

## Gate notes

- Original submission date (`2026-11-11`), table fetch timestamps (`2026-11-10`), and prior-art credits are preserved from combined `PR #1053` and scoped strictly to order `n = 81` per `kit/SUBMIT.md` Section 1.
- Three independent skeptic audits (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) inspected the single-order `n = 81` package from scratch and ended `pass: true`.
- `object/M081.txt` was verified by three independent exact determinant routines (fraction-free Bareiss on Python `int`, 14-prime 61-bit CRT, and `sympy.Matrix.det(method='bareiss')`), reconstructed bit-for-bit from `generator_params` in `object/record_n081.json`, and checked against a duplicate-row negative control (`row 1 := row 0`, `det = 0 -> FAIL`).
