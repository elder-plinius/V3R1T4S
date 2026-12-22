# Honesty gate (`hadamard-maxdet-records`, `n = 93`)

- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=93`
- `status`: `CONFIRMED_SOLUTION`
- `confirmed_scope`: The explicit 93 x 93 {+1,-1} matrix in object/M093.txt (sha256 cc421e742b8cbab33385f5a449fa77b6162eba44a4901457af757e3722461c1e) establishes a new record normalized determinant D_norm = |det(X)| / 2^92 = 243 * 23^45 = 4606370798518237278290690918326366313156707348438105527266240949 for order n = 93, exceeding Orrick & Solomon 2003/2007's literature record (239 * 23^45) by +1.6736%, verified from scratch by fraction-free Bareiss elimination, 14-prime 61-bit Chinese Remainder Theorem modular elimination, and SymPy Bareiss cross-check to lie strictly below Barba's n = 1 (mod 4) upper bound (Barba ratio 0.776770), without claiming global optimality.

## Gate notes

- Original submission date (`2026-11-11`), table fetch timestamps (`2026-11-10`), and prior-art credits are preserved from combined `PR #1053` and scoped strictly to order `n = 93` per `kit/SUBMIT.md` Section 1.
- Three independent skeptic audits (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) inspected the single-order `n = 93` package from scratch and ended `pass: true`.
- `object/M093.txt` was verified by three independent exact determinant routines (fraction-free Bareiss on Python `int`, 14-prime 61-bit CRT, and `sympy.Matrix.det(method='bareiss')`), reconstructed bit-for-bit from `generator_params` in `object/record_n093.json`, and checked against a duplicate-row negative control (`row 1 := row 0`, `det = 0 -> FAIL`).
