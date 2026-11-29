# How We Found It — `coin-basket-adversarial-games`

*contributor text, unverified*

## The Brief
Two adversarial 3-basket coin games were published to the OEIS in late 2025 and early 2026:
- OEIS A392305 (Compensation points to be given to the presenter such that the game "Fill your basket" with n coins is fair., by Ruediger Jehn) had 16 known terms ($n = 1..16$), with terms beyond 16 open due to combinatorial state explosion.
- OEIS A391538 (Guaranteed win if opponent chooses one of three baskets and the player chooses the coins with values from 1 to n (see Comments for details)., by Ruediger Jehn, referencing *Game of Chests* by Fabien Niessen and Silas Rathke) had 14 known terms ($n = 1..14$) with an unproved conjectured formula $a(n) = \lfloor n(n-1)/6 \rfloor + n$ for $n > 4$.

This package establishes the independently confirmed new terms $A392305(17) = 7$ and $A392305(18) = 7$ via exhaustive decision-bracket minimax search with exact reproduction of all published calibration terms, and reports compiled Rust solver outputs for $A392305(19..20) = (8, 8)$ and $A391538(15..21) = (50, 56, 62, 69, 76, 83, 91)$.

## What Failed
- **Naive Alpha-Beta Minimax**: Standard minimax trees evaluate unbounded integer payoffs. Because payoff branches span many distinct integers, alpha-beta windowing produced frequent hash collisions and shallow cutoffs, failing to scale beyond $n=15$ in reasonable time.
- **Whole-Tree Strategy Serialization**: Dumping full state-by-state explicit strategy decision tables for $n=17$ alone generated over 7.8 million rules (tens of MB compressed / hundreds of MB in JSON), exceeding repository file-size limits, so explicit strategy-table files are not shipped in this package.
- **Unbounded Hash Growth**: Using standard library dynamic hash maps incurred heavy re-hashing and allocator overhead once state graphs exceeded $10^7$ nodes.

## What Worked
1. **$S_3$ Quotienting & Compact State Representation**:
   Permutation symmetry across the 3 baskets was quotiented out by maintaining sorted basket sums $s_0 \le s_1 \le s_2$. The third basket sum is implicitly $s_2 = T_{\text{placed}} - s_0 - s_1$. States were packed into a single 64-bit integer: `((mask as u64) << 32) | ((s0 as u64) << 16) | (s1 as u64)`.
2. **Two-Sided Boolean Decision Brackets**:
   Instead of searching for exact payoff integers, the game was converted into exact boolean decision queries: `can_placer_force_ge(mask, s0, s1, c_rem, target)`.
   This enables structural bounding: if $(s_2 - s_1) + C_{\text{rem}} < \text{target}$, the branch is pruned immediately.
   A value $v$ is settled when Placer forces $\ge v$ and Placer cannot force $\ge v + 1$ (meaning Presenter caps $\le v$).
3. **High-Performance Open-Addressing Transposition Table**:
   A zero-allocation open-addressing table with power-of-2 capacity and SplitMix64 hashing was pre-allocated, achieving sub-15s solve times for $n=17$ and solving through $n=20$ in a single session.
4. **Clean-Room Independent Verification**:
   An independent game-graph walker was constructed in clean-room Rust, verifying calibration sequences, confirming the new terms, and validating that negative controls (corrupted claims) are rejected.
