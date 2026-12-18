# REPRODUCE — N(5,7,3) ≤ 3246

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 3247 words at distance at least 3 on 5 binary and 7 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 41 terms (K 19, P 6, S 16). The SHA-256 of `object/N-5-7-3.json` matches `object/identity.json` (`e318b99fe7b691e5e2771ce4aa9962c58355b8446e201baefd82c80aaf955f84`).

I reconstructed all 43 allowed ordered-pair distance classes, including the diagonal. K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For each S row, the center sum F is integral, so (F−r)(F−r−1) ≥ 0. I computed the four-block character transform of the shell weights. The zero frequency gives the first moment per word. Squaring the transform, summing over splits with binomial multiplicities and inverting gives the ordered-pair correlation by orthogonality. I checked exact divisibility by the space size, verified the diagonal by direct shell counts and divided each row by its positive gcd.

After weighting, c₀ = `-1418623317302473286101567008010537993345285239425730609152`. The largest other coefficient is `437037374295732484056044696936765810801181308292694016` at distance (5, 1). The off-diagonal pair counts sum to M(M−1). Dividing by M bounds the nonnegative sum above by c₀ + (M−1) max cₖ. Its negative matches the stored positive margin `338525642855645921753796171484650712707645833216`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 13 below the saved upper endpoint 3259 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
