# Honesty Gate: binary-action-games-max-nash-equilibria

status: CONFIRMED_PARTIAL
confirmed_scope: Complete certified list of all 37 regular Nash equilibria (lying on 29 supports, 9 on MMMM, and 52 supports empty) for Example 4.3 of arXiv:2412.17890v2 scaled by 64, independently verified across all 81 supports in exact rational arithmetic (Partial Win p1).

## Gate Summary
- **REPRODUCE (`panel/reproduce.md`)**: `pass: true` (Verified by both `check_equilibria.py` and independent general multilinear lex-Gröbner enumerator `independent_enumerate.py` over all 81 supports on `payoff_table_64.json`, finding 37 regular equilibria on 29 supports, 9 on `MMMM`, 52 empty).
- **NOVELTY (`panel/novelty.md`)**: `pass: true` (Verified against `arXiv:2412.17890v2` [`math.CO`] by Claus Hertling and Matija Vujic, Example 4.3 and Corollary 4.4(a)/(c); novelty limited to the complete certified equilibrium list).
- **CRITERION (`panel/criterion.md`)**: `pass: true` (Literal satisfaction of Partial Win p1 with dual independent 81-support exact enumerators and non-singular Jacobians).
- **Final Verdict**: CONFIRMED_PARTIAL (p1).
