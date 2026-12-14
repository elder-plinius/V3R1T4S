# REPRODUCE — N(5,8,5) ≤ 790

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 791 words at distance at least 5 on 5 binary and 8 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 12738 terms (B 4719, E 41, F 56, K 53, P 29, R 6818, S 1022). The SHA-256 of `object/N-5-8-5.json.xz` matches `object/identity.json` (`9b33e01057f8f7a2801dd88ad11501d65824da7e10146abc7137a9253cd51b6d`).

Using all 40 pair distances, I counted 17817 ordered triple types in 3308 orbits. Word permutation preserves counts, so I grouped singleton vectors jointly and retained orientation multiplicities. E cancels by M first-word choices per pair.

K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For F, deleting up to d−1 positions preserves distinctness, bounding class size z by U. Multiplying (z−r)(z−r−1) by either z or U−z gives a nonnegative cubic. I verified every B and R cap by multinomial counts and balanced slot agreements against the distance limit. R also shortens a shared slot of at least average occupancy, preserving distance.

S expands squares. Ternary contrasts vanish unless both symbols change, giving +1 for equal changes and −1 for unequal changes. I counted ordered disjoint pairs by falling factorials, positive for 11 against 00 and negative for 10 against 01.

Only E permits signed weights. The largest nondiagonal coefficient is zero at repeated-word distance (3, 6). The M diagonal triples thus force the nonnegative sum below zero. I recovered exactly the stored margin −c₀ = `91194988319034501330937951650181315525555206682655546408960`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 1 below the saved upper endpoint 791 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
