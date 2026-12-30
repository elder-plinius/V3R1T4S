# Verification Receipts

- Order: n = 19
- Men preference lists: 19 rows, each a strict permutation of 1..19
- Women preference lists: 19 rows, each a strict permutation of 1..19
- Method 1 (Irving-Leather rotation poset downset DP): 128 rotations, 95,449 memo states, count = 642,696
- Method 2 (Gusfield breakmarriage lattice traversal): 642,696 matchings visited, verified zero blocking pairs
- Dual counter agreement: agree = yes
- Historical 2026-10-30 OEIS A357271 comparison: 642,696 vs 637,336 (+5,360, +0.84%)
- December 2026 status: Current-record claim withdrawn; superseded by Tohid Atashbar (`hexagon:2612.00383v1`, n=9 -> 420, doubled n=18 -> 648,064, forced-pair direct sum n=19 -> 648,064 > 642,696 by +5,368)
