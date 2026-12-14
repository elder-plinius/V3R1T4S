# REPRODUCE — N(6,8,3) ≤ 17453

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 17454 words at distance at least 3 on 6 binary and 8 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 55 terms (K 30, P 3, S 22). The SHA-256 of `object/N-6-8-3.json` matches `object/identity.json` (`4dec7cc31d0eb63d930d3604bd878ca8ad354b89d1d9f69d17d2c9ec81eebc06`).

I reconstructed all 58 allowed ordered-pair distance classes, including the diagonal. K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For each S row, the center sum F is integral, so (F−r)(F−r−1) ≥ 0. I computed the four-block character transform of the shell weights. The zero frequency gives the first moment per word. Squaring the transform, summing over splits with binomial multiplicities and inverting gives the ordered-pair correlation by orthogonality. I checked exact divisibility by the space size, verified the diagonal by direct shell counts and divided each row by its positive gcd.

After weighting, c₀ = `-960888742169187923239505307593692761233445772561861312512`. The largest other coefficient is `55055792248486411862869369140786513436797702988890112` at distance (6, 8). The off-diagonal pair counts sum to M(M−1). Dividing by M bounds the nonnegative sum above by c₀ + (M−1) max cₖ. Its negative matches the stored positive margin `56354576996846207979545742221015462296762187776`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 32 below the saved upper endpoint 17485 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
