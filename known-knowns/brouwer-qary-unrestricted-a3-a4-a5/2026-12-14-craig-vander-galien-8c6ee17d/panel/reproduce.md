# REPRODUCE — A3(13,6) ≤ 1416

context: fresh Codex subagent (REPRODUCE)

> A3(13,6) <= 1416 for unrestricted codes in Hamming distance.

Any larger code would contain M = 1417 words at distance at least 6 on 13 ternary positions.

I wrote my integer checker from the definition and `FORMAT.md` before reading supplied code. I verified the identity, dimensions, signs and all 1024 terms (B 170, E 10, F 12, K 13, P 6, R 505, S 253, W 55). The SHA-256 of `object/A3-13-6.json` matches `object/identity.json` (`8c6ee17d81e64bbb63304062fee25fe2a04c95b2a7e64749741d83a7d4791292`).

Using all 9 pair distances, I counted 1121 ordered triple types in 283 orbits. Word permutation preserves counts, so I grouped singleton vectors jointly and retained orientation multiplicities. E cancels by M first-word choices per pair.

K expands squared character sums by orthogonality. A purely ternary character sum has squared modulus half the sum of squared pairwise count differences, positive if 3 does not divide M. P uses balanced classes, which minimize projected agreements by convexity.

For F, deleting up to d−1 positions preserves distinctness, bounding class size z by U. Multiplying (z−r)(z−r−1) by either z or U−z gives a nonnegative cubic. I verified every B and R cap by multinomial counts and balanced slot agreements against the distance limit. R also shortens a shared slot of at least average occupancy, preserving distance.

S expands squares. Ternary contrasts vanish unless both symbols change, giving +1 for equal changes and −1 for unequal changes. I counted ordered disjoint pairs by falling factorials, positive for 11 against 00 and negative for 10 against 01.

For W I counted all center symbols by distance increments. Tags 1 and 2 sum squares on exact shells. Tags 3 and 100 subtract radius-two balls from all centers before and after each single deletion respectively. Distance stays at least five, so coverage is disjoint.

Only E permits signed weights. The largest nondiagonal coefficient is zero at repeated-word distance (0, 9). The M diagonal triples thus force the nonnegative sum below zero. I recovered exactly the stored margin −c₀ = `46098900130473230132770024045990883851776763842325079130112`.

Independent replay and `sh verify-it-yourself/run_checks.sh` agreed under hash seeds 1 and 2077 (PASS). This is 33 below the saved upper endpoint 1449 in `TABLE.md`. Live status and priority remain unchecked here.

pass: true
