# REPRODUCE — N(6,8,7) ≤ 129

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 130 words at distance at least 7 on 6 binary and 8 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 10160 terms (B 6056, E 37, F 41, K 62, P 20, R 2824, S 1120). The SHA-256 of `object/N-6-8-7.json.xz` matches `object/identity.json` (`8757573e1cce46c40287d638a3bde5aaef4d36ee773fc9210b490d48b205c67e`).

Using all 36 pair distances, I counted 13731 ordered triple types in 2549 orbits. Word permutation preserves counts, so I grouped singleton vectors jointly and retained orientation multiplicities. E cancels by M first-word choices per pair.

K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For F, deleting up to d−1 positions preserves distinctness, bounding class size z by U. Multiplying (z−r)(z−r−1) by either z or U−z gives a nonnegative cubic. I verified every B and R cap by multinomial counts and balanced slot agreements against the distance limit. R also shortens a shared slot of at least average occupancy, preserving distance.

S expands squares. Ternary contrasts vanish unless both symbols change, giving +1 for equal changes and −1 for unequal changes. I counted ordered disjoint pairs by falling factorials, positive for 11 against 00 and negative for 10 against 01.

Only E permits signed weights. The largest nondiagonal coefficient is zero at repeated-word distance (2, 5). The M diagonal triples thus force the nonnegative sum below zero. I recovered exactly the stored margin −c₀ = `60083889549303620269406973135604482283666404568335837560832`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 1 below the saved upper endpoint 130 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
