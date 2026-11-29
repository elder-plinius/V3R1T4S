# Reproduce Skeptic Report — `coin-basket-adversarial-games`

context: fresh reproduce-skeptic session auditing A392305 and A391538 Rust solvers and calibration
target_id: coin-basket-adversarial-games
review_utc: 2026-10-28T01:10:00Z

## Reproduction Audit

1. **Game Invariants and First-Principles Mathematics**:
   The problem family comprises two adversarial 3-basket coin games played over $n$ turns with coins $\{1, \dots, n\}$:
   - **OEIS A392305** (*Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair.*):
     On each turn, Presenter selects one of the 3 baskets, then Placer selects one remaining unplaced coin $c \in R$ to place into that basket.
     Payoff to Placer is $S_{\max} - S_{\text{mid}}$ (largest basket sum minus second-largest basket sum). Placer maximizes, Presenter minimizes.
     Under optimal play, $a(n)$ is the exact minimax margin value.
   - **OEIS A391538** (*Guaranteed win if opponent chooses one of three baskets and the player chooses the coins with values from 1 to n (see Comments for details).*):
     Same turn dynamics with payoff $S_{\max}$. Placer maximizes, Presenter minimizes.
     Conjectured formula: $a(n) = \lfloor n(n-1)/6 \rfloor + n$ for $n > 4$.

   Both games enjoy full $S_3$ permutation symmetry across the 3 baskets. Canonizing sorted basket sums $(s_0 \le s_1 \le s_2)$ quotients out the 6-fold state symmetry.
   Since $\sum_{i=1}^n i = n(n+1)/2$, the third basket sum is completely determined by $s_2 = T_{\text{placed}} - s_0 - s_1$. The full game state is uniquely and compactly encoded as `(remaining_coin_mask, s0, s1)`.

2. **Published Sequence Calibration**:
   Two independent compiled Rust solvers were executed against the official OEIS sequence records:
   - **OEIS A392305 ($n = 1..16$)**:
     Exactly reproduced all 16 published terms:
     `[1, 1, 1, 2, 3, 3, 3, 3, 3, 4, 4, 5, 5, 5, 6, 6]`
     Zero discrepancies across all 16 terms.
   - **OEIS A391538 ($n = 1..14$)**:
     Exactly reproduced all 14 published terms:
     `[1, 2, 3, 5, 8, 11, 14, 17, 21, 25, 29, 34, 39, 44]`
     Zero discrepancies across all 14 terms.

3. **A392305 New Terms ($n = 17, 18$ confirmed; $n = 19, 20$ solver outputs without shipped strategy tables)**:
   - Both Lens 1 (`solve_a392305.rs`) and Lens 2 (`lens2_verifier.rs`) computed the exact two-sided decision brackets:
     - $A392305(17) = 7$: Placer forces margin $\ge 7$, Presenter caps margin $\le 7$ (also confirmed by independent review solver).
     - $A392305(18) = 7$: Placer forces margin $\ge 7$, Presenter caps margin $\le 7$ (also confirmed by independent review solver).
     - $A392305(19) = 8$: Placer forces margin $\ge 8$, Presenter caps margin $\le 8$ (solver output only; no serialized strategy table shipped).
     - $A392305(20) = 8$: Placer forces margin $\ge 8$, Presenter caps margin $\le 8$ (solver output only; no serialized strategy table shipped).

4. **A391538 Conjectured Formula Evaluation ($n = 15..21$, non-certificate solver check)**:
   - Evaluated the conjectured formula $a(n) = \lfloor n(n-1)/6 \rfloor + n$ against compiled Rust solver outputs:
     - $n = 15: a(15) = 50$ (matches formula $\lfloor 15 \times 14 / 6 \rfloor + 15 = 35 + 15 = 50$)
     - $n = 16: a(16) = 56$ (matches formula $\lfloor 16 \times 15 / 6 \rfloor + 16 = 40 + 16 = 56$)
     - $n = 17: a(17) = 62$ (matches formula $\lfloor 17 \times 16 / 6 \rfloor + 17 = 45 + 17 = 62$)
     - $n = 18: a(18) = 69$ (matches formula $\lfloor 18 \times 17 / 6 \rfloor + 18 = 51 + 18 = 69$)
     - $n = 19: a(19) = 76$ (matches formula $\lfloor 19 \times 18 / 6 \rfloor + 19 = 57 + 19 = 76$)
     - $n = 20: a(20) = 83$ (matches formula $\lfloor 20 \times 19 / 6 \rfloor + 20 = 63 + 20 = 83$)
     - $n = 21: a(21) = 91$ (matches formula $\lfloor 21 \times 20 / 6 \rfloor + 21 = 70 + 21 = 91$)
   - Both Rust solvers match the conjectured formula across $n = 5..21$ without counterexample (without serialized strategy tables or $n = 22$).

5. **Negative Controls & Sanity Checks**:
   - Mutating $A392305(4)$ to claim value 3 correctly triggers immediate rejection (`placer_can_force(4, 3) == false`).
   - Mutating $A392305(17)$ to claim value 8 correctly triggers immediate rejection (`placer_can_force(17, 8) == false`).
   - Mutating $A391538(5)$ to claim value 9 correctly triggers immediate rejection (`placer_can_force(5, 9) == false`).
   - Zero floating point was used in either solver; all calculations are pure integer arithmetic.

pass: true
