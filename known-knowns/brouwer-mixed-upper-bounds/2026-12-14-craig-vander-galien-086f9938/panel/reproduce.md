# REPRODUCE — N(8,6,4) ≤ 3026

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 3027 words at distance at least 4 on 8 binary and 6 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 23378 terms (B 10613, E 55, F 87, K 62, P 46, R 11320, S 1195). The SHA-256 of `object/N-8-6-4.json.xz` matches `object/identity.json` (`086f99387b3bdebbf3930a90061798ba54dd4ac134148627b6f0a22d17937179`).

Using all 54 pair distances, I counted 28178 ordered triple types in 5164 orbits. Word permutation preserves counts, so I grouped singleton vectors jointly and retained orientation multiplicities. E cancels by M first-word choices per pair.

K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For F, deleting up to d−1 positions preserves distinctness, bounding class size z by U. Multiplying (z−r)(z−r−1) by either z or U−z gives a nonnegative cubic. I verified every B and R cap by multinomial counts and balanced slot agreements against the distance limit. R also shortens a shared slot of at least average occupancy, preserving distance.

S expands squares. Ternary contrasts vanish unless both symbols change, giving +1 for equal changes and −1 for unequal changes. I counted ordered disjoint pairs by falling factorials, positive for 11 against 00 and negative for 10 against 01.

Only E permits signed weights. The largest nondiagonal coefficient is zero at repeated-word distance (4, 4). The M diagonal triples thus force the nonnegative sum below zero. I recovered exactly the stored margin −c₀ = `23593380799596739187109875531838817345054187839470572666880`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 1 below the saved upper endpoint 3027 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
