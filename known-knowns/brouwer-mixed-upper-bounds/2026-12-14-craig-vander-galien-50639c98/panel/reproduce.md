# REPRODUCE — N(7,6,5) ≤ 406

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 407 words at distance at least 5 on 7 binary and 6 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 10797 terms (B 4589, E 43, F 55, K 55, P 29, R 5147, S 879). The SHA-256 of `object/N-7-6-5.json.xz` matches `object/identity.json` (`50639c986bc8017545b27330fe61966bf39f72445c7996f88d982848893397e4`).

Using all 42 pair distances, I counted 15095 ordered triple types in 2786 orbits. Word permutation preserves counts, so I grouped singleton vectors jointly and retained orientation multiplicities. E cancels by M first-word choices per pair.

K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For F, deleting up to d−1 positions preserves distinctness, bounding class size z by U. Multiplying (z−r)(z−r−1) by either z or U−z gives a nonnegative cubic. I verified every B and R cap by multinomial counts and balanced slot agreements against the distance limit. R also shortens a shared slot of at least average occupancy, preserving distance.

S expands squares. Ternary contrasts vanish unless both symbols change, giving +1 for equal changes and −1 for unequal changes. I counted ordered disjoint pairs by falling factorials, positive for 11 against 00 and negative for 10 against 01.

Only E permits signed weights. The largest nondiagonal coefficient is zero at repeated-word distance (4, 5). The M diagonal triples thus force the nonnegative sum below zero. I recovered exactly the stored margin −c₀ = `43064164596461646117777426543901251779827661258905050152960`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 1 below the saved upper endpoint 407 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
