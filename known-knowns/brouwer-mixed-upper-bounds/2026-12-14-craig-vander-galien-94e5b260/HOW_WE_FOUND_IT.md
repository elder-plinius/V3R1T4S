# From a pair bound to a Lean proof

contributor text, unverified

Fixing the bit leaves two ternary codes, each of size at most 333 by the table. That gives 666 again. To use the distances *between* these two codes, delete the bit but keep its sign.

The earlier written argument in [draft #1462](https://github.com/elder-plinius/V3R1T4S/pull/1462) counts nearby projections. The numerical certificate alone could not justify every inequality added to the program. For this cell a much smaller argument fits in Lean.

Give a ternary center weight two for each matching projection and one for each projection a single letter away. Call its total h. Each word contributes 18 to the sum of h. In the sum of h² each word contributes 20, and each ordered pair at ternary distance two contributes another two. Such a pair must have opposite signs. All more distant pairs contribute zero.

A nonnegative quadratic form with coefficients 14, 2, 2 at distances zero, one and two cancels those extra terms when evaluated on the signs. This gives ∑h² ≤ 34M for M words. Summing (h−1)(h−2) ≥ 0 over the 6,561 centers gives 20M ≤ 13,122.

The [reconstruction](how-we-built-it/reconstruct.py) shows how to recover the coefficients by looking at the ternary distance matrices. The proof establishes positivity by induction on coordinates using two integer contrasts, (1,−1,0) and (1,1,−2). This lets the kernel check the result without accepting any numerical spectrum or solver output as an assumption.
