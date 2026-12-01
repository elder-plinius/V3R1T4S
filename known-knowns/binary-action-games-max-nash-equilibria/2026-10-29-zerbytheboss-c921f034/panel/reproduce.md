# Reproduce Skeptic Report — `binary-action-games-max-nash-equilibria`

context: fresh reproduce-skeptic session running both check_equilibria.py and independent_enumerate.py directly on payoff_table_64.json
target_id: binary-action-games-max-nash-equilibria
review_utc: 2026-11-29T01:04:30Z

## Verification Audit

1. **Game Definition and Regularity**:
   - The game in `object/payoff_table_64.json` is **Example 4.3 of Hertling and Vujic (`arXiv:2412.17890v2` [`math.CO`]) scaled by 64**.
   - Generic means every equilibrium is regular: non-singular Jacobian $J_S = [\partial \Delta^i / \partial x_j]_{i,j \in S}$ on mixing players $S$, and strict best-response inequalities ($\Delta^i < 0$ when $x_i = 0$, $\Delta^i > 0$ when $x_i = 1$) on pure players.

2. **Dual Independent Exact Support Enumeration across All 81 Supports**:
   - `verify-it-yourself/check_equilibria.py`: verifies all 37 certified equilibria in `object/certified_37_equilibria.json` and exact payoff equivalence across all 16 pure profiles in `object/payoff_table_64.json`.
   - `verify-it-yourself/independent_enumerate.py`: reads ONLY `object/payoff_table_64.json` (without using `offsets_a`, the product formula, or derangement structure), constructs the general multilinear $\Delta^i(x_{-i})$ polynomials from the 16 pure-profile payoffs, solves all $3^4 = 81$ supports over $\mathbb{Q}$ via reduced lexicographic Gröbner bases and Sturm real-root isolation, checks strict pure slacks and Jacobians, and confirms exact equality with `object/certified_37_equilibria.json`.
   - Exact breakdown across the 81 supports (**29 non-empty supports, 52 empty supports**):
     - $k = 0$: 8 equilibria on 8 supports.
     - $k = 1$: 0 equilibria.
     - $k = 2$: 12 equilibria on 12 supports.
     - $k = 3$: 8 equilibria on 8 supports.
     - $k = 4$: 9 interior equilibria, all 9 on support `MMMM`.
     - Total: **37 regular Nash equilibria** (odd count).

3. **Determinism**:
   - `sh verify-it-yourself/run_checks.sh` executes both checks in $< 0.5$ seconds using only the Python 3 standard library.

pass: true
