# How We Found It

contributor text, unverified

We investigated the structure of the Irving-Leather rotation poset and its downsets for stable marriage instances of size $n \ge 14$.
For prime orders like $n=19$, no nontrivial lexicographic product $A[B]$ exists, although direct sums such as $18 \oplus 1$ (appending a forced pair) remain valid.
We designed a parallel simulated annealing search engine operating over preference matrix permutations guided by rotation poset downset evaluation.
The search discovered an order $n=19$ instance with 128 rotations and 95,449 memoized subproblems, yielding exactly `642,696` stable matchings.
We independently verified this count using a Gusfield breakmarriage lattice walk from the man-optimal to the woman-optimal matching, confirming zero blocking pairs on every visited matching.

*December 2026 update*: The `642,696 > 637,336` comparison against OEIS A357271 is dated strictly to `2026-10-30T11:20:00Z`. In December 2026, Tohid Atashbar (`hexagon:2612.00383v1`) published an order-9 profile with `420` stable matchings whose $K_2$ doubling yields `648,064` at `n=18` and whose forced-pair direct sum yields `648,064` at `n=19` (`+5,368` above `642,696`). The current-record claim has therefore been withdrawn.
