# A short proof for N(1,8,3)

Suppose there are M = 657 words. Delete the bit and sign the distinct ternary projections by that bit. Let A count ordered pairs at ternary distance two. Their signs must be opposite. No two projections are at distance one.

At each ternary center let h be twice the number of projections identical to the center, plus the number at distance one. Then ∑h = 18M and ∑h² = 20M + 2A. Each distance-two pair has two common neighbors. Summing (h−1)(h−2) ≥ 0 gives A ≥ 17M−3⁸ = 4,608.

Write D₁ and D₂ for the ternary distance-one and distance-two matrices. The eigenvalues of 7I + D₁ + D₂, by character weight, are 135, 90, 54, 27, 9, 0, 0, 9, 27. They follow by adding 7 to the coefficients of degrees one and two of (1+2z)^(8−j)(1−z)^j. The quadratic form on the signed projection vector is therefore 7M−A ≥ 0, giving A ≤ 4,599, a contradiction. This proves N(1,8,3) ≤ 656.
