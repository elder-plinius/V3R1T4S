# Honesty gate (`hadamard-maxdet-records`, `n = 109`)

- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=109`
- `status`: `CONFIRMED_SOLUTION`
- `confirmed_scope`: The explicit 109 x 109 {+1,-1} matrix in object/M109.txt (sha256 1fccabd94b96c84918d52a1b7d1f19073c5e9a096fc63bf93d7896d683926e7a) establishes a new record normalized determinant D_norm = |det(X)| / 2^108 = 309 * 27^53 = 2250287355442438900295757619807994219684406160806013443723720866712282032585703 for order n = 109, exceeding Rokicki 2005's literature record (1.8775e+78 (Rokicki 2005)) by +19.8565%, +6.1856% above merged V3R1T4S PR #155 (291 * 27^53), and +4.0404% above earlier open V3R1T4S PR #540 (297 * 27^53), verified from scratch by fraction-free Bareiss elimination, 14-prime 61-bit Chinese Remainder Theorem modular elimination, and SymPy Bareiss cross-check to lie strictly below Barba's n = 1 (mod 4) upper bound (Barba ratio 0.776900), without claiming global optimality.

## Gate notes

- Original submission date (`2026-11-11`), table fetch timestamps (`2026-11-10`), and prior-art credits are preserved from combined `PR #1053` and scoped strictly to order `n = 109` per `kit/SUBMIT.md` Section 1.
- Three independent skeptic audits (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) inspected the single-order `n = 109` package from scratch and ended `pass: true`.
- `object/M109.txt` was verified by three independent exact determinant routines (fraction-free Bareiss on Python `int`, 14-prime 61-bit CRT, and `sympy.Matrix.det(method='bareiss')`), reconstructed bit-for-bit from `generator_params` in `object/record_n109.json`, and checked against a duplicate-row negative control (`row 1 := row 0`, `det = 0 -> FAIL`).
