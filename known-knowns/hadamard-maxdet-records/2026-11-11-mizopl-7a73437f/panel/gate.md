# Honesty gate (`hadamard-maxdet-records`, `n = 101`)

- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=101`
- `status`: `CONFIRMED_SOLUTION`
- `confirmed_scope`: The explicit 101 x 101 {+1,-1} matrix in object/M101.txt (sha256 7a73437f328d439894c0371878c17a9e83e0a93b2c04e0fdf90d8fbb8effc8b4) establishes a new record normalized determinant D_norm = |det(X)| / 2^100 = 7626 * 25^48 = 96253652211446976449117472621544444599805956386262550950050354003906250 for order n = 101, exceeding Orrick & Solomon 2003/2007's literature record (7110 * 25^48) by +7.2574%, verified from scratch by fraction-free Bareiss elimination, 14-prime 61-bit Chinese Remainder Theorem modular elimination, and SymPy Bareiss cross-check to lie strictly below Barba's n = 1 (mod 4) upper bound (Barba ratio 0.860635), without claiming global optimality.

## Gate notes

- Original submission date (`2026-11-11`), table fetch timestamps (`2026-11-10`), and prior-art credits are preserved from combined `PR #1053` and scoped strictly to order `n = 101` per `kit/SUBMIT.md` Section 1.
- Three independent skeptic audits (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) inspected the single-order `n = 101` package from scratch and ended `pass: true`.
- `object/M101.txt` was verified by three independent exact determinant routines (fraction-free Bareiss on Python `int`, 14-prime 61-bit CRT, and `sympy.Matrix.det(method='bareiss')`), reconstructed bit-for-bit from `generator_params` in `object/record_n101.json`, and checked against a duplicate-row negative control (`row 1 := row 0`, `det = 0 -> FAIL`).
