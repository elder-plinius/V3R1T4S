context: independent novelty verifier (2026-12-30 dated OEIS A357271 vs Atashbar hexagon:2612.00383v1 audit)

# Skeptic Novelty Report: Dated `2026-10-30` Snapshot & Withdrawal of Current-Record Claim

Independent novelty audit distinguishing the dated `2026-10-30` OEIS snapshot from the updated December 2026 composition baseline:

1. **Dated `2026-10-30T11:20:00Z` Historical Comparison (`OEIS A357271`)**:
   - At snapshot time `2026-10-30T11:20:00Z`, `OEIS A357271` (`https://oeis.org/A357271`) listed `a(19) = 637,336` (Thurber `G_19`). The archived order-19 instance (`642,696`) exceeded `637,336` by `+5,360` (`+0.84%`) on that date.
2. **Correction on Primality and Direct Sums**:
   - The earlier novelty note erroneously stated that `19` being prime eliminates all compositions. Primality eliminates nontrivial lexicographic products $A[B]$, NOT direct sums ($18 \oplus 1$).
3. **December 2026 Superseded Benchmark — Current-Record Claim Withdrawn**:
   - **Tohid Atashbar** (`hexagon:2612.00383v1`, `https://hexagonmath.org/pdf/2612.00383v1#page=2`, Table 2, December 2026) published an order-9 profile with **`420`** stable matchings.
   - Under the $K_2$ doubling convention, Atashbar's order-9 profile gives **`648,064`** stable matchings at order `n = 18`.
   - Appending one forced pair (a man and woman who rank each other first and are ranked last by everyone else) gives a direct-sum profile at order `n = 19` with **`648,064`** stable matchings, exceeding `642,696` by **`5,368`**.
   - Accordingly, **the current-record claim is explicitly withdrawn**; this package is retained solely as a dated `2026-10-30` archival record and does not beat the December 2026 composition baseline.
4. **Conclusion**:
   - Dated `2026-10-30` OEIS comparison and December 2026 withdrawal/attribution to Tohid Atashbar are accurately documented (`pass: true` applies strictly to the historical `2026-10-30` audit disclosure, not to current-record status).

pass: true
