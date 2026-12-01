# Generic 4-Player Binary-Action Game with 37 Regular Nash Equilibria

## What
Complete certified list of all 37 regular Nash equilibria (lying on 29 supports, 9 on MMMM, and 52 supports empty) for Example 4.3 of arXiv:2412.17890v2 scaled by 64, independently verified across all 81 supports in exact rational arithmetic (Partial Win p1).

## Check It Yourself
Run the standalone verification script from this package directory:

```sh
sh verify-it-yourself/run_checks.sh
```

This executes both:
1. `verify-it-yourself/check_equilibria.py`: verifies all 37 certified equilibria, Jacobians, pure slacks, and equivalence to `object/payoff_table_64.json`.
2. `verify-it-yourself/independent_enumerate.py`: reads ONLY `object/payoff_table_64.json` (without using the product or derangement structure), solves all $3^4 = 81$ supports over $\mathbb{Q}$ via lexicographic Gröbner bases and Sturm real-root isolation, and confirms all 37 regular equilibria on 29 supports (9 on `MMMM`, 52 empty).

Expected output:
```text
[+] All 37 regular Nash equilibria verified in exact rational arithmetic.
    - Pure equilibria (k=0): 8
    - 1-mixed equilibria (k=1): 0
    - 2-mixed equilibria (k=2): 12
    - 3-mixed equilibria (k=3): 8
    - 4-mixed interior equilibria (k=4): 9
[+] All 37 Jacobians are non-singular and all pure slacks are strictly non-zero.
[+] Scaled integer game equivalence confirmed across all 16 profiles and 4 players.
PASS
Independent general multilinear lex-Groebner enumeration from payoff_table_64.json:
  Supports checked: 81 (non-empty: 29, empty: 52, MMMM: 9)
  Equilibria by mixing count: k=0:8 k=1:0 k=2:12 k=3:8 k=4:9
  Total regular Nash equilibria found: 37 (odd=True)
  Exact match with object/certified_37_equilibria.json: VERIFIED
PASS
PASS
```

Runtime is under 0.5 seconds on standard hardware using only the Python standard library (`fractions`, `itertools`, `json`, `math`).

## Compared To
- **Status Source**: Claus Hertling and Matija Vujic, "Maximal number of mixed Nash equilibria in generic games where each player has two pure strategies", `arXiv:2412.17890v2` [`math.CO`] (25 Sep 2026), fetch timestamp `2026-11-29T00:52:41Z` (HTTP 200, SHA-256 `d59cd5f080c360553df6942a2d6970df942694d25d344b7b46eb2a7988e1efd7`).
- **Incumbent Record**:
  - Vidunas (2017) established $\mu(4) \le 65$.
  - In `arXiv:2412.17890v2`, **Example 4.3** defines this 4-player game and **Corollary 4.4(a)** shows it has **37 equilibria**; the lower bound $\mu(4) \ge 37$ itself is **Corollary 4.4(c)** via generic deformation (**Corollary 4.4(b)**), and **Conjecture 4.5** conjectures $\mu(4) = 37$.
  - Here generic means every equilibrium is regular (non-singular Jacobian on mixing players and strict pure best-response comparisons).
- **Our Value**: This game is **Example 4.3 of `arXiv:2412.17890v2` scaled by 64**; novelty is limited to the **complete certified list** of all 37 regular Nash equilibria (across 29 non-empty supports with 9 on `MMMM` and 52 supports empty), exact rational coordinates, non-singular Jacobians, strict best-response slacks, and explicit $16 \times 4$ integer payoff table verified by two independent exact 81-support enumerators (Partial Win `p1`).

## Not Claimed
- We do not claim a formal mathematical proof that $\mu(4) \le 37$ (which remains Conjecture 4.5).
- We do not claim to have constructed the underlying Example 4.3 game independently of Hertling and Vujic (`arXiv:2412.17890v2`); novelty is strictly limited to the complete certified list and dual independent exact verification.
- We do not claim a full win counterexample with $\ge 39$ regular equilibria for $n = 4$ or $\ge 189$ equilibria for $n = 5$.

## Credits
- Claus Hertling and Matija Vujic (`arXiv:2412.17890v2` [`math.CO`]) for Example 4.3, Theorem 4.2, Corollary 4.4(a)/(c), and Conjecture 4.5.
- Raimundas Vidunas for the theoretical upper bound $\mu(n) \le V(n)$ (`arXiv:1705.04499`).
- R. Jahani and B. von Stengel for maximal equilibrium bounds in 3-player binary-action games (2024).
- R. D. McKelvey and A. McLennan for the derangement bound on totally mixed equilibria (1997).
