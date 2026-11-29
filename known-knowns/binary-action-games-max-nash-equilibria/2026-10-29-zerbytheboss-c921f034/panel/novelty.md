# Novelty Skeptic Report — `binary-action-games-max-nash-equilibria`

context: fresh novelty-skeptic session auditing arXiv:2412.17890v2 metadata and scope of Example 4.3 certification
target_id: binary-action-games-max-nash-equilibria
review_utc: 2026-11-29T01:04:30Z

## Novelty & Literature Audit

1. **Live Status Verification**:
   - Status Source URL: `https://arxiv.org/abs/2412.17890v2`
   - Authors: Claus Hertling and Matija Vujic
   - Exact Title: *"Maximal number of mixed Nash equilibria in generic games where each player has two pure strategies"*
   - Category: `math.CO` (Combinatorics; cross-listed `cs.GT`, `math.OC`), dated 25 Sep 2026
   - Canonical HTML SHA-256: `d59cd5f080c360553df6942a2d6970df942694d25d344b7b46eb2a7988e1efd7` (HTTP 200, fetched `2026-11-29T00:52:41Z`).

2. **Exact Attribution of Theorems and Game Construction**:
   - Vidunas (2017, `arXiv:1705.04499`) established the upper bound $\mu(4) \le 65$.
   - In `arXiv:2412.17890v2`, **Example 4.3** explicitly defines this 4-player binary-action game ($a_j^i = p_j^*(i)/4$), and **Corollary 4.4(a)** establishes it has **37 equilibria** (with generic deformation in **Corollary 4.4(b)** giving the lower bound $\frac{1}{2}(V(n) + !n) \le \mu(n; 2, \dots, 2)$ in **Corollary 4.4(c)**, and **Conjecture 4.5** conjecturing $\mu(4) = 37$).
   - The game in `object/payoff_table_64.json` is **Example 4.3 of `arXiv:2412.17890v2` scaled by 64** (generic in the sense that every equilibrium is regular).
   - Novelty is strictly limited to providing the **complete certified list** of all 37 regular Nash equilibria (on 29 supports, 9 on `MMMM`, 52 empty), with exact rational coordinates, non-singular Jacobians, strict best-response slacks, and dual independent 81-support exact enumeration.

3. **Repository Check**:
   - `TROPHY_CASE.md` contains zero prior complete certified lists for this target.

pass: true
