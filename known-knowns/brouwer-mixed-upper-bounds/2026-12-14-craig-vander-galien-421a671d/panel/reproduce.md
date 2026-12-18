# REPRODUCE — N(8,5,3) ≤ 3082

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 3083 words at distance at least 3 on 8 binary and 5 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 46 terms (K 15, P 2, S 29). The SHA-256 of `object/N-8-5-3.json` matches `object/identity.json` (`421a671d6a265a33ec318e6e2e1e5d9aa480ca83cbf63fc83c1d7ceaf079cf76`).

I reconstructed all 49 allowed ordered-pair distance classes, including the diagonal. K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For each S row, the center sum F is integral, so (F−r)(F−r−1) ≥ 0. I computed the four-block character transform of the shell weights. The zero frequency gives the first moment per word. Squaring the transform, summing over splits with binomial multiplicities and inverting gives the ordered-pair correlation by orthogonality. I checked exact divisibility by the space size, verified the diagonal by direct shell counts and divided each row by its positive gcd.

After weighting, c₀ = `-48830368835061644721840367365536624939333250507739561459712`. The largest other coefficient is `15843727720646569611058619677333450195370291109891670016` at distance (2, 1). The off-diagonal pair counts sum to M(M−1). Dividing by M bounds the nonnegative sum above by c₀ + (M−1) max cₖ. Its negative matches the stored positive margin `28917180557701519994931437202013307053434470400`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 5 below the saved upper endpoint 3087 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
