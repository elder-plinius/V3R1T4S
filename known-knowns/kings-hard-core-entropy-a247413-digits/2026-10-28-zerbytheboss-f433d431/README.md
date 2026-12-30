# Non-Attacking Kings Hard-Core Gas Entropy Constant (OEIS A247413)

## What
36 fractional digits of the King's hard-core gas entropy constant OEIS A247413 (1.342643951124601297851730161875740395, with 37th stored fractional digit 7 in object/a247413_certified_digits.txt), extending beyond the 26 live OEIS digits by 10 digits, corroborated independently across Baxter's IRF CTMRG (chi = 16..64) and reflection-symmetric row-to-row MPO VUMPS (D = 16..68) over three truncation increases each, alongside an explicit finite-width Collatz-Wielandt enclosure [1.3426438426, 1.3426439525] from complete ordered orbit vectors for W = 16, 20, 24 that shares 6 decimal places and does not claim p1.

## Numerical Estimate vs Rigorous Finite-Width Enclosure
We strictly separate the two results in this package:

1. **High-Precision Numerical Estimate (Main Target, 36 Fractional Digits)**:
   - Stored object (`object/a247413_certified_digits.txt`): `1.3426439511246012978517301618757403957` (37 fractional digits stored; 36 fractional digits claimed across three truncation increases in both independent methods, and the 37th fractional digit `7` confirmed by CTMRG `chi = 52..64` and VUMPS `D = 60..68`).
   - **Method 1 — Baxter IRF Corner Transfer Matrix RG** (`how-we-built-it/ctmrg_king_mpfr.cpp`, 192-bit MPFR):
     - `chi = 52`: `1.342643951124601297851730161875740395717717331`
     - `chi = 56`: `1.342643951124601297851730161875740395719330198`
     - `chi = 60`: `1.342643951124601297851730161875740395719416454`
     - `chi = 64`: `1.342643951124601297851730161875740395719437166`
   - **Method 2 — Reflection-Symmetric Row-to-Row MPO VUMPS** (`how-we-built-it/vumps_king_mpfr.cpp`, 192-bit MPFR):
     - `D = 56`: `1.342643951124601297851730161875740395584803510`
     - `D = 60`: `1.342643951124601297851730161875740395707407188`
     - `D = 64`: `1.342643951124601297851730161875740395717464993`
     - `D = 68`: `1.342643951124601297851730161875740395719168816`
   - Full truncation schedules (`chi = 16..64` and `D = 16..68`) are shipped in `verify-it-yourself/dual_method_convergence.json`.

2. **Rigorous Finite-Width Collatz-Wielandt Enclosure (Does Not Meet `p1`)**:
   - Complete ordered cyclic-orbit vectors are shipped in `verify-it-yourself/full_vec_W16.json` (143 orbits), `full_vec_W20.json` (766 orbits), and `full_vec_W24.json` (4,341 orbits), cross-checked entry-by-entry against the 20-entry samples in `object/cert_vec_W{16,20,24}.json`.
   - Independently applying the exact periodic king transfer operator $T_W$ in exact integer arithmetic with outward rounding gives:
     - $\lambda_0(16) \in [111.525958707219986717546402943087529271, 111.525958707219986717546402943087529272]$ (gap $\le 2 \times 10^{-38}$)
     - $\lambda_0(20) \in [362.424328605072150056708773034884674945, 362.424328605072150056708773034884674946]$ (gap $\le 8 \times 10^{-38}$)
     - $\lambda_0(24) \in [1177.770415544885733661307339831734707780, 1177.770415544885733661307339831734707782]$ (gap $\le 6 \times 10^{-37}$)
   - Exact outward-rounded Calkin-Wilf inequalities yield:
     $$\kappa \in [1.3426438426051860068438247,\; 1.3426439524786839214392354]$$
   - Bracket width: $1.0987 \times 10^{-7}$, sharing only **6 decimal places** (`1.342643`). This does **not** meet the 12-decimal `p1` partial-win threshold, so `p1` is explicitly dropped.

## Check It Yourself
Run the standalone checker from this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Runtime is under 5 seconds in standard Python 3 with no third-party dependencies. It independently enumerates all cyclic orbits, applies the exact transfer operator $T_W$ to all 143 / 766 / 4,341 vector components with outward rounding, verifies the 36-fractional-digit dual-method consensus across three truncation increases, verifies OEIS A063443 for $n = 1..12$, and runs built-in negative regression checks rejecting any missing orbit component and rejecting `[1.34264384, 1.342643952]` (or the recomputed 6-place enclosure) as a 12-place enclosure.

To reproduce the high-precision dual-method computations from `how-we-built-it/`:
```sh
clang++ -O3 -std=c++17 how-we-built-it/ctmrg_king_mpfr.cpp -lmpfr -lgmp -o ctmrg_king_mpfr && ./ctmrg_king_mpfr
clang++ -O3 -std=c++17 how-we-built-it/vumps_king_mpfr.cpp -lmpfr -lgmp -o vumps_king_mpfr && ./vumps_king_mpfr
python3 how-we-built-it/ctmrg_solver.py
python3 how-we-built-it/strip_prony_solver.py
```

## Compared To
- **Status Source**: OEIS Foundation Inc., Online Encyclopedia of Integer Sequences, sequence A247413.
- **Published Literature Record**: 18 digits (`1.34264395112460129`) by Kai Liang (*Independent Set Enumeration in King Graphs by Tensor Network Contractions*, arXiv:2505.12776v2, June 2025, added to OEIS 2025-10-24).
- **Live OEIS Entry**: 26 digits (`1,3,4,2,6,4,3,9,5,1,1,2,4,6,0,1,2,9,7,8,5,1,7,3,0,1`) added by Anzal Abidi on October 18, 2026.
- **Our Numerical Value**: 36 fractional digits (`1.342643951124601297851730161875740395`, stored to 37 fractional digits ending in `7`), matching all 18 published digits and all 26 live OEIS digits while providing 10 net-new digits stable across both Baxter IRF CTMRG and reflection-symmetric MPO VUMPS over three truncation increases.

## Not Claimed
- We do not claim partial win `p1` (a rigorous 12-decimal enclosure): the width-20/24 Collatz-Wielandt enclosure spans $1.10 \times 10^{-7}$ and shares only 6 decimal places.
- We do not claim proof of transcendence or irrationality of $\kappa = e^{\text{entropy}}$.
- We do not claim exact closed-form algebraic expressions for the King's hard-core partition function on the square lattice.
- We do not claim physical results for models beyond unit activity ($\lambda = 1$) or non-square lattice geometries.

## Credits
- Kai Liang for the 18-digit tensor-network CTM calculation (arXiv:2505.12776).
- Anzal Abidi for the 26-digit expansion in OEIS A247413.
- Herbert Wilf and Neil Calkin for the transfer matrix boundary method.
- V3R1T4S multi-agent discovery architecture.
