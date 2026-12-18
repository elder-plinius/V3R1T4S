# REPRODUCE — N(1,8,3) ≤ 656

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 657 words at distance at least 3 on 1 binary and 8 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 8 terms (K 7, S 1). The SHA-256 of `object/N-1-8-3.json` matches `object/identity.json` (`f236e740b38292edd56a75d581b1c743a27473c03afc7b1403dffa10f8b0169d`).

I reconstructed all 14 allowed ordered-pair distance classes, including the diagonal. K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity.

For each S row, the center sum F is integral, so (F−r)(F−r−1) ≥ 0. I computed the four-block character transform of the shell weights. The zero frequency gives the first moment per word. Squaring the transform, summing over splits with binomial multiplicities and inverting gives the ordered-pair correlation by orthogonality. I checked exact divisibility by the space size, verified the diagonal by direct shell counts and divided each row by its positive gcd.

After weighting, c₀ = `-983116869414912108775226581641442567026854921764864`. The largest other coefficient is `51596502920367898998161108335501246464` at distance (1, 3). The off-diagonal pair counts sum to M(M−1). Dividing by M bounds the nonnegative sum above by c₀ + (M−1) max cₖ. Its negative matches the stored positive margin `983116869381064802859465239898648879958766104084480`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 10 below the saved upper endpoint 666 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
