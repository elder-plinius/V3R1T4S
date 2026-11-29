# How We Found It — `binary-action-games-max-nash-equilibria`

*contributor text, unverified*

## The Brief
Milestone W8-M5 attacked the open question of the maximum number of regular Nash equilibria $\mu(4)$ in 4-player binary-action games $\{0, 1\}^4$.
Vidunas (2017) established $\mu(4) \le 65$. Claus Hertling and Matija Vujic (`arXiv:2412.17890v2` [`math.CO`], *"Maximal number of mixed Nash equilibria in generic games where each player has two pure strategies"*) explicitly defined **Example 4.3** and showed it has **37 equilibria** (**Corollary 4.4(a)**), establishing the lower bound $\mu(4) \ge 37$ (**Corollary 4.4(c)**) and conjecturing $\mu(4) = 37$ (**Conjecture 4.5**).
Here, generic means every equilibrium is regular (non-singular Jacobian on mixing players and strict best-response comparisons on pure players).
Our goal was twofold:
1. Materialize **Example 4.3 of `arXiv:2412.17890v2` scaled by 64** as an explicit integer payoff table and produce the **complete certified list** of all 37 regular Nash equilibria with exact rational coordinates, Jacobians, and slacks (Partial Win `p1`), verified by two independent exact 81-support enumerators.
2. Execute a parallel perturbation search across multilinear payoff space to hunt for counterexamples with $\ge 39$ equilibria.

## What Failed
Directly searching from random dense payoff matrices almost never encounters games with more than 15–20 equilibria; the high-equilibrium configurations occupy small regions in $\mathbb{R}^{64}$.
Furthermore, naive continuous optimization frequently gets trapped in non-isolated boundary equilibria where players have zero slack.

## What Worked
1. **Explicit Rational Support Enumeration of Example 4.3 (Scaled by 64)**:
   We instantiated Example 4.3 of Hertling and Vujic (`arXiv:2412.17890v2`) with offset matrix:
   $a_1^2 = 1/4, a_1^3 = 1/2, a_1^4 = 3/4$,
   $a_2^1 = 3/4, a_2^3 = 1/4, a_2^4 = 1/2$,
   $a_3^1 = 1/2, a_3^2 = 3/4, a_3^4 = 1/4$,
   $a_4^1 = 1/4, a_4^2 = 1/2, a_4^3 = 3/4$.
   We checked all $3^4 = 81$ support patterns in exact rational arithmetic (`fractions.Fraction`) using both `how-we-built-it/solve_exact_support.py` and the independent general multilinear lex-Gröbner enumerator `verify-it-yourself/independent_enumerate.py` (which reads only `object/payoff_table_64.json` without using the product or derangement structure).
   Both confirm that the **37 equilibria lie on 29 supports (9 on `MMMM`) and 52 supports have none**:
   - 8 pure equilibria ($k=0$, 8 supports)
   - 0 1-mixed equilibria ($k=1$, 0 supports)
   - 12 2-mixed equilibria ($k=2$, 12 supports)
   - 8 3-mixed equilibria ($k=3$, 8 supports)
   - 9 4-mixed interior equilibria ($k=4$, all 9 on support `MMMM`)
   Every equilibrium has a non-singular Jacobian submatrix and strict pure-strategy slacks.

2. **Integer Scaling**:
   Scaling all payoffs of Example 4.3 by $L = 64$ yielded the explicit integer game `object/payoff_table_64.json` with payoffs in $\{-18, -6, -2, 0, 2, 6, 18\}$, preserving all 37 regular equilibria by positive affine invariance.

3. **Parallel Perturbation Search**:
   A multithreaded search evaluating 2,963,000 perturbed candidate games observed zero instances exceeding 37 equilibria.
