# REPRODUCE — N(4,9,4) ≤ 4589

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 4590 words at distance at least 4 on 4 binary and 9 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 17268 terms (B 7293, E 42, F 65, K 49, P 34, R 8713, S 1072). The SHA-256 of `object/N-4-9-4.json.xz` matches `object/identity.json` (`891f0813e08989bb8e03740dbfbaf8a30534b1bc9355f6b48d4eb9fa8b25dd1c`).

Using all 41 pair distances, I counted 20176 ordered triple types in 3799 orbits. Word permutation preserves counts, so I grouped singleton vectors jointly and retained orientation multiplicities. E cancels by M first-word choices per pair.

K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For F, deleting up to d−1 positions preserves distinctness, bounding class size z by U. Multiplying (z−r)(z−r−1) by either z or U−z gives a nonnegative cubic. I verified every B and R cap by multinomial counts and balanced slot agreements against the distance limit. R also shortens a shared slot of at least average occupancy, preserving distance.

S expands squares. Ternary contrasts vanish unless both symbols change, giving +1 for equal changes and −1 for unequal changes. I counted ordered disjoint pairs by falling factorials, positive for 11 against 00 and negative for 10 against 01.

Only E permits signed weights. The largest nondiagonal coefficient is zero at repeated-word distance (2, 6). The M diagonal triples thus force the nonnegative sum below zero. I recovered exactly the stored margin −c₀ = `38366917334731762840706202444312953968065766980736870514688`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 1 below the saved upper endpoint 4590 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
