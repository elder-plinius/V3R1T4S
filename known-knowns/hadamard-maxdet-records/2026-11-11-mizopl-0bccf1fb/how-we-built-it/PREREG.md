# Prospective Preregistration (`hadamard-maxdet-records`, order `n = 97`)

- `target_id`: `hadamard-maxdet-records`
- `cell`: `n=97`
- `frozen_utc`: `2026-11-11T00:05:00Z` (original campaign freeze from combined submission `PR #1053`, split into one order per package per `kit/SUBMIT.md` Section 1)
- `direction`: `max` (`D_norm = |det(X)| / 2^96` for `X in {-1, +1}^(97 x 97)`)
- `open_scope`: Order `n = 97` (`n = 1 mod 4`), whose prior record in W. P. Orrick's archived MaxDet catalog, G. Butbaia et al. (`arXiv:2608.22518v3` / `Math-AI-Caltech/hadamard-maxdet`), and merged `V3R1T4S` claims lies strictly below Barba's (1933) upper bound `sqrt(193) * 96^48`.
- `acceptance_rule`: Explicit `97 x 97` `{+1, -1}` matrix verified by fraction-free Bareiss integer elimination, independent 14-prime 61-bit Chinese Remainder Theorem modular elimination, and `sympy.Matrix.det(method='bareiss')` to satisfy `D_norm > max(literature_record, live_v3r1t4s_record)` and `|det(X)|^2 < 193 * 96^96`, while rejecting duplicate-row and corrupted-matrix controls.
