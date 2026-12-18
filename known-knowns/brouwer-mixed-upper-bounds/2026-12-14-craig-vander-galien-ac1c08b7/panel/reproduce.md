# REPRODUCE — N(10,4,3) ≤ 4080

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 4081 words at distance at least 3 on 10 binary and 4 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 16876 terms (B 7976, E 51, F 84, K 54, P 44, R 7895, S 772). The SHA-256 of `object/N-10-4-3.json.xz` matches `object/identity.json` (`ac1c08b72287d12d9505f9a449474a7cb91b97c7dc3bc0f49f5396dc5abbfee8`).

Using all 50 pair distances, I counted 17751 ordered triple types in 3280 orbits. Word permutation preserves counts, so I grouped singleton vectors jointly and retained orientation multiplicities. E cancels by M first-word choices per pair.

K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For F, deleting up to d−1 positions preserves distinctness, bounding class size z by U. Multiplying (z−r)(z−r−1) by either z or U−z gives a nonnegative cubic. I verified every B and R cap by multinomial counts and balanced slot agreements against the distance limit. R also shortens a shared slot of at least average occupancy, preserving distance.

S expands squares. Ternary contrasts vanish unless both symbols change, giving +1 for equal changes and −1 for unequal changes. I counted ordered disjoint pairs by falling factorials, positive for 11 against 00 and negative for 10 against 01.

Only E permits signed weights. The largest nondiagonal coefficient is zero at repeated-word distance (4, 3). The M diagonal triples thus force the nonnegative sum below zero. I recovered exactly the stored margin −c₀ = `52711246915676321124880048528718473274997025173664543277056`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 1 below the saved upper endpoint 4081 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
