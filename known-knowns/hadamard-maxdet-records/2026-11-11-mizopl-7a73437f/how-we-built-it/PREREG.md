# Prospective Preregistration (`hadamard-maxdet-records`, order `n = 101`)

- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=101`
- `frozen_utc`: `2026-11-11T00:05:00Z` (original campaign freeze from combined submission `PR #1053`, split into one order per package per `kit/SUBMIT.md` Section 1)
- `direction`: `max` (`D_norm = |det(X)| / 2^100` for `X in {-1, +1}^(101 x 101)`)
- `open_scope`: Order `n = 101` (`n = 1 mod 4`), whose prior record in W. P. Orrick's archived MaxDet catalog, G. Butbaia et al. (`arXiv:2608.22518v3` / `Math-AI-Caltech/hadamard-maxdet`), and merged `V3R1T4S` claims lies strictly below Barba's (1933) upper bound `sqrt(201) * 100^50`.
- `acceptance_rule`: Explicit `101 x 101` `{+1, -1}` matrix verified by fraction-free Bareiss integer elimination, independent 14-prime 61-bit Chinese Remainder Theorem modular elimination, and `sympy.Matrix.det(method='bareiss')` to satisfy `D_norm > max(literature_record, live_v3r1t4s_record)` and `|det(X)|^2 < 201 * 100^100`, while rejecting duplicate-row and corrupted-matrix controls.
