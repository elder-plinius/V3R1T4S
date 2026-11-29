# Criterion Skeptic Report — `binary-action-games-max-nash-equilibria`

context: fresh criterion-skeptic session auditing PREREG.md compliance, 29/52 support counts, and dual enumerator checks
target_id: binary-action-games-max-nash-equilibria
review_utc: 2026-11-29T01:04:30Z

## Success Criterion Clause-by-Clause Audit

### 1. Verbatim Success Criterion:
> "CONFIRMED by an explicit game with rational payoffs (for each of the n players a payoff table over the 2^n pure profiles) that is generic in the sense that every equilibrium is regular (for each equilibrium the indifference system of the players who mix has a nonsingular Jacobian there, and every pure-strategy best-response comparison at the equilibrium is strict) and that has (a) at least 39 Nash equilibria for n = 4, refuting Conjecture 4.5, or (b) at least 189 Nash equilibria for n = 5, exceeding both the formula value 185 and the printed 187. The full equilibrium list must be produced by exact support enumeration (all 3^n combinations of 'plays 0', 'plays 1', 'mixes' per player), each support's polynomial system solved exactly (Gröbner basis or resultants with certified real-root isolation), every candidate checked against all best-response inequalities in exact arithmetic, and the count reproduced by a second, independently written enumerator (for example one using a different computer algebra system). Since generic counts are odd, an even count signals an error. Alternatively, (c) a kernel-checked formal proof (Lean, Rocq/Coq or Isabelle, with no sorry, admit or extra axioms, and an axiom audit) that mu(4) <= 63 is also a full win; a written or computer-assisted upper-bound argument whose analytic steps are not formalised does not count. For the equilibrium-count constructions, also beat any higher count from later published games or valid compositions of published games with the same total player count. Disclose whether the game is a composition and cite its components. Unmerged submissions are not bars."

### 2. Partial Win p1 Summary:
> - **p1**: "An explicit generic 4-player binary-action game with rational payoffs and exactly 37 equilibria, every equilibrium listed with exact algebraic coordinates and certified as in the success criterion. The published lower bound relies on a deformation argument; an explicit certified example makes it checkable by anyone and gives the search a verified starting point."

### 3. Clause Analysis:

- **Assessment against Full Success Criterion:**
  - Route (a) ($\ge 39$ equilibria), Route (b) ($n = 5$ with $\ge 189$ equilibria), and Route (c) (formal proof $\mu(4) \le 63$) are not claimed. The claim strictly targets Partial Win **p1**.

- **Assessment against Partial Win p1:**
  - **Explicit Game with Rational Payoffs**:
    - **Example 4.3 of `arXiv:2412.17890v2` scaled by $L = 64$**, given explicitly as an integer payoff table across all $2^4 = 16$ pure strategy profiles for all 4 players in `object/payoff_table_64.json`, with all 37 equilibria listed in `object/certified_37_equilibria.json`.
  - **Genericity and Regularity**:
    - Generic means every equilibrium is regular: for all pure players, best-response slacks are strictly non-zero ($|\text{slack}| \ge 1/64 > 0$), and for all mixed players, the Jacobian matrix $J_S$ is non-singular:
      - $k=0$: $\det(J_0) = 1 \neq 0$
      - $k=2$: $\det(J_2) \in \{-9/256, -9/64, -1/64\} \neq 0$
      - $k=3$: $\det(J_3) = -3/1024 \neq 0$
      - $k=4$: $\det(J_4) \in \{1/65536, 1/4096, -1/4096, -1/16384\} \neq 0$
  - **Exact Support Enumeration by Two Independent Solvers**:
    - All $3^4 = 81$ support combinations were exhaustively solved over $\mathbb{Q}$ by both `how-we-built-it/solve_exact_support.py` and the independent general multilinear lex-Gröbner enumerator `verify-it-yourself/independent_enumerate.py` (operating directly on `object/payoff_table_64.json` without using product or derangement structure, with recorded output in `verify-it-yourself/independent_enumerator_output.txt`).
    - The **37 equilibria lie on 29 supports (9 on `MMMM`) and 52 supports have none**.
  - **Oddness Check**: $N_{eq} = 37$ is odd.
  - Partial Win **p1** is satisfied.

### 4. Confirmed Scope:
confirmed_scope: Complete certified list of all 37 regular Nash equilibria (lying on 29 supports, 9 on MMMM, and 52 supports empty) for Example 4.3 of arXiv:2412.17890v2 scaled by 64, independently verified across all 81 supports in exact rational arithmetic (Partial Win p1).

pass: true
