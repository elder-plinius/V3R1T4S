# The Record We Beat (Dated Historical Snapshot; Current-Record Claim Withdrawn)

- **Record Audit Updated (UTC)**: 2026-12-30T02:05:00Z
- **Table**: OEIS A357271 "Lower bounds for the maximum number of stable matchings in the stable marriage problem based on composing smaller instances." (Dan Eilers, 2022)
- **URL**: https://oeis.org/A357271
- **Original Snapshot Fetched (UTC)**: 2026-10-30T11:20:00Z, HTTP status 200, one plain curl request (User-Agent naming V3R1T4S)
- **SHA-256 of Fetched Page**: `eb2e6427969a1a71390a94b0dd41f957ac0e5eea26a60d262d618e904604a733`
- **Historical Extracted Cell (`2026-10-30`)**: `a(19) = 637,336` (Thurber 2002 $G_{19}$ construction; `a(18) = 456,300`).
- **Correction on Composition Closure (Primality vs Direct Sum)**: Primality of `19` rules out nontrivial lexicographic products $A[B]$, NOT direct sums ($18 \oplus 1$).
- **December 2026 Superseded Benchmark (Current-Record Claim Withdrawn)**:
  - **Tohid Atashbar**, *"Instances of the stable marriage problem with 420 stable matchings at n=9 and 1854 at n=11"*, `hexagon:2612.00383v1` (https://hexagonmath.org/pdf/2612.00383v1#page=2, Table 2, December 2026) constructs an order `n = 9` instance with `420` stable matchings.
  - Applying the $K_2$ doubling convention yields an order `n = 18` instance with **`648,064`** stable matchings.
  - Taking the direct sum with one forced pair (a man and woman who rank each other first and are ranked last by everyone else, so they must match in every stable matching) yields an order `n = 19` instance with **`648,064`** stable matchings (`18 (+) 1 = 648,064 x 1`).
  - Because `648,064` exceeds this package's `642,696` by **`5,368`** stable matchings, **the current-record claim is explicitly withdrawn**; the `642,696 > 637,336` comparison is dated strictly to the `2026-10-30T11:20:00Z` OEIS A357271 snapshot (see `panel/novelty.md`).
