# Record We Beat — `binary-action-games-max-nash-equilibria`

target_id: binary-action-games-max-nash-equilibria
table_url: https://arxiv.org/abs/2412.17890v2
fetch_time: 2026-11-29T00:52:41Z
http_status: 200
page_sha256: d59cd5f080c360553df6942a2d6970df942694d25d344b7b46eb2a7988e1efd7

## Published Incumbent Status
- Primary Reference: Claus Hertling and Matija Vujic, "Maximal number of mixed Nash equilibria in generic games where each player has two pure strategies", `arXiv:2412.17890v2` [`math.CO`] (25 Sep 2026).
- Status Source: `https://arxiv.org/abs/2412.17890v2` retrieved `2026-11-29T00:52:41Z` (HTTP 200, SHA-256 `d59cd5f080c360553df6942a2d6970df942694d25d344b7b46eb2a7988e1efd7`).
- Published Record:
  - Vidunas (2017, arXiv:1705.04499) established the upper bound $\mu(4) \le 65$.
  - In `arXiv:2412.17890v2`, **Example 4.3** explicitly constructs the 4-player product two-action game with offsets $a_j^i = p_j^*(i)/4$ and establishes it has **37 equilibria** (**Corollary 4.4(a)**); **Corollary 4.4(c)** establishes the lower bound $\frac{1}{2}(V(n) + !n) \le \mu(n; 2, \dots, 2)$ ($\mu(4) \ge 37$) via generic deformations (**Corollary 4.4(b)**).
  - Conjecture 4.5 conjectures $\mu(4) = 37$.
- Package Scope (Partial Win `p1`): This game is **Example 4.3 of `arXiv:2412.17890v2` scaled by 64**, where generic means every equilibrium is regular (non-singular mixing Jacobian and strict pure best-response comparisons). Novelty is limited to providing the **complete certified list** of all 37 regular Nash equilibria (lying on 29 supports, 9 on `MMMM`, with 52 supports empty), exact rational coordinates, non-singular Jacobians, strict slacks, and explicit $16 \times 4$ integer payoff table verified across all 81 supports by two independent exact enumerators.
