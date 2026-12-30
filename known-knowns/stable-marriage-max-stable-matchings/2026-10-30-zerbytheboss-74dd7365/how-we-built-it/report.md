# Lens 1 Report: Stable Marriage Search Archive (Dated `2026-10-30`; Current-Record Claim Withdrawn)

claim level: negative (historical 2026-10-30 count verified; current-record claim withdrawn after Dec 2026 Atashbar 648,064)

## Summary of Historical `2026-10-30` Results

| Order $n$ | Status | `2026-10-30` OEIS A357271 | Archived Exact Count | Method 1 (Poset DP) | Method 2 (Lattice) | Dual Agreement | Dec 2026 Status |
|---|---|---|---|---|---|---|---|
| $n = 19$ | Prime | 637,336 | **642,696** | 642,696 (0.0150s) | 642,696 (0.4525s) | YES | Superseded by Atashbar `648,064` ($18 \oplus 1$) |
| $n = 18$ | Composite | 456,300 | **530,528** | 530,528 (0.0133s) | 530,528 (0.4176s) | YES | Superseded by Atashbar `648,064` ($Atashbar_9[K_2]$) |
| $n = 22$ | Composite | 11,221,136 | **12,277,568** | 12,277,568 (0.1323s) | 12,277,568 (14.5059s) | YES | Auxiliary archive only |
| $n = 14$ | Composite | 20,176 | **23,744** | 23,744 (0.0016s) | 23,744 (0.0094s) | YES | Auxiliary archive only (below $Jo_7[K_2]=24,992$) |

## Mathematical Methodology & December 2026 Correction
1. **Prime Order $n=19$ Search**:
   - Primality of `19` rules out nontrivial lexicographic products $A[B]$, NOT direct sums ($18 \oplus 1$).
   - Multi-cycle simulated annealing with geometric cooling and adaptive kick-step local climbing from Thurber's $G_{19}$ profile discovered an explicit profile with 128 exposed rotations whose down-set DP evaluates to exactly `642,696` stable matchings.
2. **December 2026 Supersession**:
   - Tohid Atashbar (`hexagon:2612.00383v1`, Table 2) published an `n = 9` instance with `420` stable matchings; $K_2$ doubling gives `648,064` at `n = 18`, and a forced-pair direct sum ($18 \oplus 1$) gives `648,064` at `n = 19`, exceeding `642,696` by `5,368`. The current-record claim is withdrawn.
3. **Dual Independent Counting Verification**:
   - Method 1: Irving-Leather rotation poset closed-set (down-set) counting via memoized bitsets (`count_poset`).
   - Method 2: Gusfield breakmarriage recursion verifying zero blocking pairs on every visited matching (`count_lattice_verified`).
   - All archived instances exhibit exact agreement between both counting methods.
