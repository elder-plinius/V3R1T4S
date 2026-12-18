# REPRODUCE — N(6,8,6) ≤ 526

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 527 words at distance at least 6 on 6 binary and 8 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 14814 terms (B 7258, E 44, F 57, K 62, P 29, R 6080, S 1284). The SHA-256 of `object/N-6-8-6.json.xz` matches `object/identity.json` (`d7c1a616050e8fe505c381bcecfea60ecffa2ee44a8ec4448b8369c4a62eb9cd`).

Using all 43 pair distances, I counted 21659 ordered triple types in 3992 orbits. Word permutation preserves counts, so I grouped singleton vectors jointly and retained orientation multiplicities. E cancels by M first-word choices per pair.

K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For F, deleting up to d−1 positions preserves distinctness, bounding class size z by U. Multiplying (z−r)(z−r−1) by either z or U−z gives a nonnegative cubic. I verified every B and R cap by multinomial counts and balanced slot agreements against the distance limit. R also shortens a shared slot of at least average occupancy, preserving distance.

S expands squares. Ternary contrasts vanish unless both symbols change, giving +1 for equal changes and −1 for unequal changes. I counted ordered disjoint pairs by falling factorials, positive for 11 against 00 and negative for 10 against 01.

Only E permits signed weights. The largest nondiagonal coefficient is zero at repeated-word distance (3, 6). The M diagonal triples thus force the nonnegative sum below zero. I recovered exactly the stored margin −c₀ = `73560736223318406370578492770689286859060545854275590291456`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 1 below the saved upper endpoint 527 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
