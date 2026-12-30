# Stable Marriage Order-19 Profile (`642,696` Stable Matchings — Historical `2026-10-30` Snapshot; Current-Record Claim Withdrawn)

## What

Historical 2026-10-30 verified order-19 stable marriage profile (object/instance_n19.txt) admitting exactly 642,696 stable matchings (dual-verified by Irving-Leather rotation poset downset DP and Gusfield breakmarriage lattice walk), which exceeded the 2026-10-30 OEIS A357271(19) = 637,336 Thurber G19 value by +5,360 (+0.84%) at snapshot time, but does not hold a current record and is explicitly withdrawn as a current-record claim because Tohid Atashbar's December 2026 order-9 instance (420, hexagon:2612.00383v1) yields 648,064 at order 18 by K2 doubling and 648,064 at order 19 via a forced-pair direct sum (exceeding 642,696 by 5,368).

## Check It Yourself

Execute the standalone verification suite from the package root:

```bash
sh verify-it-yourself/run_checks.sh
```

This compiles `verify-it-yourself/smcount3.c` with the system C compiler and runs the dual independent counter (Irving-Leather rotation poset downset DP and Gusfield breakmarriage lattice walk) on `object/instance_n19.txt`, checking complete strict permutation properties and verifying that both counting methods report exactly `642,696` stable matchings.

## Compared To

- **Dated Historical Comparison (`2026-10-30T11:20:00Z`)**: OEIS A357271 (`https://oeis.org/A357271`, Dan Eilers, 2022) listed Thurber's `G_19` lower bound as `a(19) = 637,336` (`a(18) = 456,300`). As of `2026-10-30`, `object/instance_n19.txt` (`642,696`) exceeded `637,336` by `+5,360` (`+0.84%`).
- **Correction on Composition Closure**: Although `19` is prime (ruling out nontrivial lexicographic products $A[B]$), a **direct sum** $18 \oplus 1$ (appending one forced pair who rank each other first and are ranked last by everyone else) remains valid at order `19`.
- **Superseded December 2026 Benchmark (Current-Record Claim Withdrawn)**: Tohid Atashbar (`hexagon:2612.00383v1`, `https://hexagonmath.org/pdf/2612.00383v1#page=2`, Table 2) constructed an order-9 profile with **`420`** stable matchings. Applying $K_2$ doubling yields **`648,064`** at order `18`, and taking the forced-pair direct sum $18 \oplus 1$ preserves **`648,064`** at order `19` — exceeding `642,696` by **`5,368`**. This package does **not** hold a current record and explicitly withdraws the current-record claim.

## Not Claimed

- **No current record is claimed** at `n = 19` (superseded by Tohid Atashbar's December 2026 construction + $K_2$ doubling + forced-pair direct sum giving `648,064 > 642,696`) or at any composite order (`n = 14, 18, 22` archived in `how-we-built-it/`).
- No claim is made that `642,696` is the global maximum $f(19)$, nor for incomplete preferences or ties.
- Any future replacement claim would be submitted as a fresh single-cell package with the seven-column `INDEX.csv`, verifying that both counters reproduce `420` (Atashbar `n=9`) and `648,064` (doubled `n=18` and forced-pair `n=19`) and strictly exceed `648,064`.

## Credits

- Contributor: `@HindsightWise`
- **Tohid Atashbar**, *"Instances of the stable marriage problem with 420 stable matchings at n=9 and 1854 at n=11"*, `hexagon:2612.00383v1` (https://hexagonmath.org/pdf/2612.00383v1, December 2026) — the order-9 `420` construction whose $K_2$ doubling (`648,064` at `n=18`) and forced-pair direct sum (`648,064` at `n=19`) supersede this package.
- **Dan Eilers** and **Edward G. Thurber** (2002) for OEIS A357271 (`https://oeis.org/A357271`) and base constructions.
- **Ong, Ang, Ho, Eilers, Marks, and Buzi** (`https://oeis.org/A357271/a357271_1.txt`) for the odd-order hill-climbing base instances.
- V3R1T4S project contributors and maintainers.
