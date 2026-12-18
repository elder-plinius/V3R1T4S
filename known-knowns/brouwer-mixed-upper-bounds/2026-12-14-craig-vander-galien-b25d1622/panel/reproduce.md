# REPRODUCE — N(8,6,6) ≤ 272

context: fresh Codex subagent (REPRODUCE)

> N(m,n,d) is defined as the maximum number of vectors of length m+n with m binary and n ternary coordinates and mutual distance at least d.

Any larger code would contain M = 273 words at distance at least 6 on 8 binary and 6 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 10995 terms (B 5736, E 44, F 50, K 62, P 27, R 4056, S 1020). The SHA-256 of `object/N-8-6-6.json.xz` matches `object/identity.json` (`b25d1622a6831ccac246807039bf183c8911b4fcb6f3129a378cc007198142e6`).

Using all 43 pair distances, I counted 15924 ordered triple types in 2928 orbits. Word permutation preserves counts, so I grouped singleton vectors jointly and retained orientation multiplicities. E cancels by M first-word choices per pair.

K expands squared character sums by orthogonality. Binary signs enforce parity. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. Mixed characters require only nonnegativity. P uses balanced classes, which minimize projected agreements by convexity.

For F, deleting up to d−1 positions preserves distinctness, bounding class size z by U. Multiplying (z−r)(z−r−1) by either z or U−z gives a nonnegative cubic. I verified every B and R cap by multinomial counts and balanced slot agreements against the distance limit. R also shortens a shared slot of at least average occupancy, preserving distance.

S expands squares. Ternary contrasts vanish unless both symbols change, giving +1 for equal changes and −1 for unequal changes. I counted ordered disjoint pairs by falling factorials, positive for 11 against 00 and negative for 10 against 01.

Only E permits signed weights. The largest nondiagonal coefficient is zero at repeated-word distance (4, 5). The M diagonal triples thus force the nonnegative sum below zero. I recovered exactly the stored margin −c₀ = `72004989423588215509860698997997622126299258210474426105856`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 1 below the saved upper endpoint 273 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
