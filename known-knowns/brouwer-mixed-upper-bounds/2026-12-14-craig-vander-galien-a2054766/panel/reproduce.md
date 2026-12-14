# REPRODUCE — N(7,7,3) ≤ 12167

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 12168 words at distance at least 3 on 7 binary and 7 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 56 terms (K 34, P 2, S 20). The SHA-256 of `object/N-7-7-3.json` matches `object/identity.json` (`a2054766586c30ae389e623e8207454c6c0f5200bca89052181d3cd2fb2ffbf1`).

I reconstructed all 59 allowed ordered-pair distance classes, including the diagonal. K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For each S row, the center sum F is integral, so (F−r)(F−r−1) ≥ 0. I computed the four-block character transform of the shell weights. The zero frequency gives the first moment per word. Squaring the transform, summing over splits with binomial multiplicities and inverting gives the ordered-pair correlation by orthogonality. I checked exact divisibility by the space size, verified the diagonal by direct shell counts and divided each row by its positive gcd.

After weighting, c₀ = `-222349456478597544659544241372316941397966334620171644174336`. The largest other coefficient is `18274797113378960576779301562866601320225629114342572032` at distance (7, 2). The off-diagonal pair counts sum to M(M−1). Dividing by M bounds the nonnegative sum above by c₀ + (M−1) max cₖ. Its negative matches the stored positive margin `115731321870479256919003134781105185965570260992`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 4 below the saved upper endpoint 12171 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
