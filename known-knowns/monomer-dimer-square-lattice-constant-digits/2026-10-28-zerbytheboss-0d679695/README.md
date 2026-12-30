# Monomer-Dimer Square Lattice Entropy Constant (OEIS A028420)

## What
Verified 28 stable fractional digits of the square-lattice monomer-dimer entropy constant h2 = 0.6627989728337459151551962343 and growth rate kappa = 1.9402153514832679617073980181 on the frozen object file (extending Yong Kong's 2006 11-12 decimals by 16-17 digits and exceeding the 20-decimal criterion), supported by two independent converged methods agreeing to 33+ fractional digits across at least three truncation increases (converged h2 = 0.66279897283374591515519623439772556...), exact OEIS A028420 counts for n <= 14, and a separate rigorous width-15/16 Collatz-Wielandt enclosure [0.6627989727893191, 0.6627989728449089] sharing 9 decimal places (explicitly not claiming p1).

## Numerical Estimate vs Rigorous Enclosure
We strictly separate the two results:

1. **High-Precision Numerical Estimate (Two Independent Methods, >= 3 Truncation Increases):**
   - **Method 1 (Gauge-Invariant Symmetric CTMRG on Rank-4 Monomer-Dimer Vertex Tensor, 332-bit MPFR, tolerance 1e-75):**
     - `chi = 16`: `h2 = 0.662798972833745915155196234397310340516387843`
     - `chi = 20`: `h2 = 0.662798972833745915155196234397725148728539713`
     - `chi = 24`: `h2 = 0.662798972833745915155196234397725566058251853`
     - `chi = 28`: `h2 = 0.662798972833745915155196234397725566093069688`
     - `chi = 32`: `h2 = 0.662798972833745915155196234397725566093292507`
     - `chi = 36`: `h2 = 0.662798972833745915155196234397725566093293128`
   - **Method 2 (Reflection-Symmetric VUMPS / Uniform Boundary-MPS on Infinite Row-to-Row MPO, 192-bit MPFR, gradient <= 1e-23):**
     - `D = 12`: `h2 = 0.662798972833745915155196233912265072221618459`
     - `D = 16`: `h2 = 0.662798972833745915155196234397310340516385883`
     - `D = 20`: `h2 = 0.662798972833745915155196234397725148728197411`
     - `D = 24`: `h2 = 0.662798972833745915155196234397725566058251851`
     - `D = 28`: `h2 = 0.662798972833745915155196234397725566093069688`
     - `D = 32`: `h2 = 0.662798972833745915155196234397725566093292507`
   - **Decimal-29 Reconciliation on Frozen `object/`:** During independent fixed-point verification, we found that the original `object/h2_monomer_dimer_certified_digits.txt` (kept byte-identical to preserve submission commitment `0d679695`) came from an earlier 34-step `log(norm_t)` CTMRG stop and diverges from the converged dual-method thermodynamic value at decimal place 29 (`8` in the frozen file vs `9` in both converged methods). Accordingly, we narrow the claimed precision on the frozen object file from 31 to **28 fractional digits** (`0.6627989728337459151551962343`), while shipping the full converged 33+-digit dual-method convergence table in `verify-it-yourself/dual_method_convergence.json`.

2. **Rigorous Finite-Width Collatz-Wielandt Enclosure (NOT `p1`):**
   - Complete ordered cyclic orbit vectors are shipped in `verify-it-yourself/full_vec_W{12,13,14,15,16}.json` (`352, 632, 1182, 2192, 4116` orbits) and cross-checked entry-by-entry against `object/certificate_vectors.json`.
   - Independently applying the periodic monomer-dimer transfer matrix from vertex definition in exact integer arithmetic with outward rounding gives:
     $$0.66279897278931919786\dots \le h_2 \le 0.66279897284490895360\dots$$
     (width $5.56 \times 10^{-11}$, sharing **9** decimal places `0.662798972`).
   - Because 9 shared decimal places is below the 12-decimal `p1` threshold, the `p1` designation is **dropped**.

## Check It Yourself
Run the standalone checker from this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:
```text
Verified 28 claimed fractional digits of object h2: 0.6627989728337459151551962343
Verified 28 claimed fractional digits of object kappa: 1.9402153514832679617073980181
Verified dual-method convergence (CTMRG chi=24..36 & VUMPS D=20..32 agree on 33 frac digits): 0.662798972833745915155196234397725
Verified agreement with Kong (2006) 12-decimal estimate and bracket [0.662798972831, 0.662798972845]: OK
Verified full-vector Collatz-Wielandt enclosure (W=15 odd 2192 orbits, W=16 even 4116 orbits): [0.6627989727893191, 0.6627989728449089] (9 shared decimals; NOT p1)
Verified exact reproduction of OEIS A028420 for n=1..14: OK
Verified regression self-tests (missing component, 12-place p1 rejection, decimal-29 detection): OK
PASS
```

Runtime is ~2.5 seconds in standard Python 3 with no third-party dependencies.

To re-run the full arbitrary-precision discovery pipelines from `how-we-built-it/`:
```sh
python3 how-we-built-it/ctmrg_monomer_dimer.py
python3 how-we-built-it/cylinder_transfer_solver.py
```

## Compared To
- **Status Source**: Yong Kong, "Monomer-dimer model in two-dimensional rectangular lattices with fixed dimer density", Phys. Rev. E 74, 061102 (2006), arXiv:cond-mat/0610690.
- **Incumbent Literature Record**: $h_2 = 0.662798972834$ with bracket $[0.662798972831, 0.662798972845]$ ("11 correct digits") by Yong Kong (2006).
- **Previous Certified Bounds**: 8 decimals by Shmuel Friedland and Uri Peled (Adv. Appl. Math. 2005, arXiv:math/0402009).
- **Our Advance**: 28 verified fractional digits on the frozen object file (and 33+ stable fractional digits across both converged methods), exceeding the 20-decimal criterion and extending Kong's 11-12 decimal estimate by 16-17 digits.
- **Finite-Width Enclosure**: Rigorous 9-decimal enclosure $[0.6627989727893191, 0.6627989728449089]$ (width $5.56 \times 10^{-11}$) from full-vector width-15 and width-16 periodic transfer matrices; explicitly does not meet the 12-decimal `p1` threshold.

## Not Claimed
- We do not claim partial win `p1` (the width-15/16 enclosure shares only 9 decimal places, below the 12-decimal `p1` threshold).
- We do not claim decimal place 29 or beyond from the frozen `object/h2_monomer_dimer_certified_digits.txt` file (its 29th decimal `8` reflects an early 34-step `log(norm_t)` stop rather than the converged `9`).
- We do not claim a closed-form algebraic or hypergeometric formula for the monomer-dimer partition function.
- We do not claim physical results for models with non-unit monomer activity or on non-square lattices.
- We do not claim proof of transcendence or irrationality of $e^{h_2}$.

## Credits
- Yong Kong for the 2006 fixed-density numerical calculation and bracket (Phys. Rev. E 74, 061102).
- Rodney J. Baxter for the 1968 heuristic and the Corner Transfer Matrix method.
- Shmuel Friedland and Uri Peled for the 2005 transfer-matrix bound framework (Adv. Appl. Math. 34, 486).
- V3R1T4S multi-agent discovery architecture.
