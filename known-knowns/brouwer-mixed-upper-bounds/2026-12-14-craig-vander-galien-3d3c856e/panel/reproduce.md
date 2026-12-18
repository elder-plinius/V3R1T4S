# REPRODUCE — N(6,6,3) ≤ 2320

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 2321 words at distance at least 3 on 6 binary and 6 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 42 terms (K 19, P 2, S 21). The SHA-256 of `object/N-6-6-3.json` matches `object/identity.json` (`3d3c856e2e2754a6f050d46eab69aee6abe81cbea5bca2f7ea7104a02d251860`).

I reconstructed all 44 allowed ordered-pair distance classes, including the diagonal. K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For each S row, the center sum F is integral, so (F−r)(F−r−1) ≥ 0. I computed the four-block character transform of the shell weights. The zero frequency gives the first moment per word. Squaring the transform, summing over splits with binomial multiplicities and inverting gives the ordered-pair correlation by orthogonality. I checked exact divisibility by the space size, verified the diagonal by direct shell counts and divided each row by its positive gcd.

After weighting, c₀ = `-468086850366029116774078195569945619517954114769603526656`. The largest other coefficient is `201761571408219571471936636900746285043000360073953280` at distance (0, 4). The off-diagonal pair counts sum to M(M−1). Dividing by M bounds the nonnegative sum above by c₀ + (M−1) max cₖ. Its negative matches the stored positive margin `4698959710959185197960214238218193279398031917056`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 12 below the saved upper endpoint 2332 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
