# REPRODUCE — N(4,10,6) ≤ 1035

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 1036 words at distance at least 6 on 4 binary and 10 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 13200 terms (B 5451, E 37, F 53, K 54, P 27, R 6338, S 1240). The SHA-256 of `object/N-4-10-6.json.xz` matches `object/identity.json` (`6261e792d7ce6e3c923be4560d25e86acaed97f145e4823bc4b60d2bbec3c583`).

Using all 36 pair distances, I counted 19058 ordered triple types in 3576 orbits. Word permutation preserves counts, so I grouped singleton vectors jointly and retained orientation multiplicities. E cancels by M first-word choices per pair.

K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For F, deleting up to d−1 positions preserves distinctness, bounding class size z by U. Multiplying (z−r)(z−r−1) by either z or U−z gives a nonnegative cubic. I verified every B and R cap by multinomial counts and balanced slot agreements against the distance limit. R also shortens a shared slot of at least average occupancy, preserving distance.

S expands squares. Ternary contrasts vanish unless both symbols change, giving +1 for equal changes and −1 for unequal changes. I counted ordered disjoint pairs by falling factorials, positive for 11 against 00 and negative for 10 against 01.

Only E permits signed weights. The largest nondiagonal coefficient is zero at repeated-word distance (2, 7). The M diagonal triples thus force the nonnegative sum below zero. I recovered exactly the stored margin −c₀ = `41304557504409336797162559807811233016605834636505607307264`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 1 below the saved upper endpoint 1036 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
