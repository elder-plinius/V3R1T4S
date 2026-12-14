# REPRODUCE — N(4,9,3) ≤ 12847

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 12848 words at distance at least 3 on 4 binary and 9 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 42 terms (K 13, P 1, S 28). The SHA-256 of `object/N-4-9-3.json` matches `object/identity.json` (`e3915a0df9572a319fd18af1f873c267ee0c8db7de5232928b04956a0fd0063e`).

I reconstructed all 45 allowed ordered-pair distance classes, including the diagonal. K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For each S row, the center sum F is integral, so (F−r)(F−r−1) ≥ 0. I computed the four-block character transform of the shell weights. The zero frequency gives the first moment per word. Squaring the transform, summing over splits with binomial multiplicities and inverting gives the ordered-pair correlation by orthogonality. I checked exact divisibility by the space size, verified the diagonal by direct shell counts and divided each row by its positive gcd.

After weighting, c₀ = `-1494997693929435954996393324256438799262553289663121981440`. The largest other coefficient is `116369400943625031947689206870027991013901350777913344` at distance (4, 1). The off-diagonal pair counts sum to M(M−1). Dividing by M bounds the nonnegative sum above by c₀ + (M−1) max cₖ. Its negative matches the stored positive margin `6685169564430083597189198706962636219269251072`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 40 below the saved upper endpoint 12887 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
