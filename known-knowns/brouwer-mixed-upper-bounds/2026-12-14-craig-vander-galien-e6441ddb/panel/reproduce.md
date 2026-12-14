# REPRODUCE — N(4,10,4) ≤ 12825

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 12826 words at distance at least 4 on 4 binary and 10 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 44 terms (K 29, P 1, S 14). The SHA-256 of `object/N-4-10-4.json` matches `object/identity.json` (`e6441ddb8e391ab8d9d38b3c0fb13e1116f49b372620644b386731cde9763d4f`).

I reconstructed all 46 allowed ordered-pair distance classes, including the diagonal. K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For each S row, the center sum F is integral, so (F−r)(F−r−1) ≥ 0. I computed the four-block character transform of the shell weights. The zero frequency gives the first moment per word. Squaring the transform, summing over splits with binomial multiplicities and inverting gives the ordered-pair correlation by orthogonality. I checked exact divisibility by the space size, verified the diagonal by direct shell counts and divided each row by its positive gcd.

After weighting, c₀ = `-2643735571698827056896324016697347207216457364070266306560`. The largest other coefficient is `206139225839491088184798972237427299194960448604602368` at distance (4, 3). The off-diagonal pair counts sum to M(M−1). Dividing by M bounds the nonnegative sum above by c₀ + (M−1) max cₖ. Its negative matches the stored positive margin `307353850926277197752342095041089610716240936960`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 297 below the saved upper endpoint 13122 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
