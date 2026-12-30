# How We Built It: Stable Marriage Order-19 Profile (Dated `2026-10-30` Archive)

We developed an Irving-Leather rotation poset dynamic program and simulated annealing search engine (`smcount3.c` and `make_instances.py`).
For prime order $n=19$ (where no nontrivial lexicographic product $A[B]$ exists, though direct sums such as $18 \oplus 1$ still apply), simulated annealing over rotation poset extensions discovered an instance admitting `642,696` stable matchings, exceeding the `2026-10-30` OEIS A357271 value of `637,336` (`+5,360`, `+0.84%`).
Archived auxiliary composite-order constructions (`n=14: 23,744`, `n=18: 530,528`, `n=22: 12,277,568`) are kept for provenance only and are not claimed as current records.

*December 2026 update*: Tohid Atashbar (`hexagon:2612.00383v1`, Table 2) published an `n=9` profile with `420` stable matchings, yielding `648,064` at `n=18` by $K_2$ doubling and `648,064` at `n=19` by forced-pair direct sum (`+5,368` above `642,696`). Accordingly, the current-record claim is explicitly withdrawn.

All archived instances were independently verified using dual counting algorithms (poset downset DP and Gusfield lattice traversal) with exact agreement.
