context: independent criterion verifier (2026-12-30 single-cell scope and withdrawal compliance audit)

# Skeptic Criterion Report: Stable Marriage Order-19 Profile (Withdrawn Current-Record Scope)

Independent compliance evaluation against `known-unknowns/record-tables/stable-marriage-max-stable-matchings.md`:

1. **Explicit Preference Lists & Permutation Property**:
   - `object/instance_n19.txt` specifies 19 men and 19 women, each row a strict complete permutation of `{1, ..., 19}` with zero omissions or duplicates.
2. **Dual Independent Counting**:
   - Verified `642,696` stable matchings via Method 1 (Irving-Leather rotation poset downset DP) and Method 2 (Gusfield breakmarriage lattice traversal with per-matching blocking-pair check), with exact agreement.
3. **Composition Closure & Current-Record Status**:
   - Corrected the prior primality claim: direct sums ($18 \oplus 1$) apply at prime `n = 19`.
   - Under Tohid Atashbar's December 2026 `hexagon:2612.00383v1` benchmark (`n=9 -> 420`, $K_2$-doubled `n=18 -> 648,064`, forced-pair direct sum `n=19 -> 648,064 > 642,696`), the current-record criterion is **not** met today.
   - `panel/gate.md`, `README.md`, `INDEX.csv` (updated to 7 columns, single cell `n=19`), and `the-record-we-beat/record.md` explicitly date the OEIS A357271 comparison to `2026-10-30T11:20:00Z` and withdraw the current-record claim.
   - Any replacement claim must be submitted as a fresh single-cell package with 7-column `INDEX.csv`, verifying `420` and `648,064` on both counters and strictly exceeding `648,064`.
4. **Conclusion**:
   - Scope matches the verified dated `2026-10-30` archival record with explicit withdrawal of any current-record claim.

pass: true
