# REPRODUCE — N(8,6,3) ≤ 8316

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 8317 words at distance at least 3 on 8 binary and 6 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 56 terms (K 21, P 3, S 32). The SHA-256 of `object/N-8-6-3.json` matches `object/identity.json` (`bbc8b58dc3a1f7ffe109ce93e8802b7b57a8ee0945cfd5ed12f63b2318d0b61c`).

I reconstructed all 58 allowed ordered-pair distance classes, including the diagonal. K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For each S row, the center sum F is integral, so (F−r)(F−r−1) ≥ 0. I computed the four-block character transform of the shell weights. The zero frequency gives the first moment per word. Squaring the transform, summing over splits with binomial multiplicities and inverting gives the ordered-pair correlation by orthogonality. I checked exact divisibility by the space size, verified the diagonal by direct shell counts and divided each row by its positive gcd.

After weighting, c₀ = `-439976518948067490290483986551647107722324813132201656844288`. The largest other coefficient is `52907229310732848057105264931147035562116753145091588096` at distance (7, 0). The off-diagonal pair counts sum to M(M−1). Dividing by M bounds the nonnegative sum above by c₀ + (M−1) max cₖ. Its negative matches the stored positive margin `13125847596603384228359987761893977620010237952`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 15 below the saved upper endpoint 8331 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
