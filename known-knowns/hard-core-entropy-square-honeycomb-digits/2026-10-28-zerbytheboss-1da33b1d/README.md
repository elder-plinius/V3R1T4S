# Square-Lattice Hard-Core Lattice Gas Entropy Constant (OEIS A085850)

## What
64 fractional digits (65 total significant digits) of the square-lattice hard-core lattice gas entropy constant OEIS A085850 (1.5030480824753322643220663294755536893857810386103050620281017359), confirming Baxter's (1999) flagged fractional digits 41-43 ('810') as correct (p3), corroborated independently across Baxter's unrotated IRF CTMRG (chi = 24..112), reflection-symmetric 45-degree bipartite-decimated MPO VUMPS (D = 12..132), and 45-degree rotated sublattice CTMRG (chi_rot = 16..104) over at least three truncation increases each, alongside explicit finite-width Collatz-Wielandt enclosures from complete ordered dihedral orbit vectors for W = 16, 18, 20 spanning 2.50e-7 (20/16) and 9.01e-8 (20/18) that do not claim p1.

## Numerical Estimate vs Rigorous Finite-Width Enclosure
We strictly separate the high-precision numerical estimate from the finite-width rigorous bounds, and reconcile the digit count explicitly:

1. **High-Precision Numerical Estimate (64 Fractional Digits / 65 Significant Digits, plus `p3`)**:
   - Stored object (`object/a085850_certified_digits.txt`): `1.5030480824753322643220663294755536893857810386103050620281017359` — exactly **64 fractional digits** after the decimal point (**65 total significant digits** including the leading `1`).
   - Fractional digits 41–43 are `810`, confirming Baxter's (1999) flagged final three digits (`p3`).
   - **Method 1 — Baxter's Unrotated Square-Lattice IRF CTMRG** (`how-we-built-it/ctmrg_hsq_mpfr.cpp`, 256-to-264-bit MPFR):
     - `chi =  96`: `1.503048082475332264322066329475553689385781038610305062028101735931948112`
     - `chi = 100`: `1.503048082475332264322066329475553689385781038610305062028101735933492623`
     - `chi = 104`: `1.503048082475332264322066329475553689385781038610305062028101735933787310`
     - `chi = 108`: `1.503048082475332264322066329475553689385781038610305062028101735933842435`
     - `chi = 112`: `1.503048082475332264322066329475553689385781038610305062028101735933849018`
   - **Method 2 — Reflection-Symmetric 45-Degree Bipartite-Decimated Row-to-Row MPO VUMPS** (`how-we-built-it/vumps_hsq_mpfr.cpp`, 256-bit MPFR):
     - `D = 120`: `1.503048082475332264322066329475553689385781038610305062028101735926777819`
     - `D = 124`: `1.503048082475332264322066329475553689385781038610305062028101735932432793`
     - `D = 128`: `1.503048082475332264322066329475553689385781038610305062028101735933387325`
     - `D = 132`: `1.503048082475332264322066329475553689385781038610305062028101735933706126`
   - **Additional Independent Corroboration — 45-Degree Rotated Unconstrained Sublattice CTMRG** (`how-we-built-it/ctmrg_hsq_rot45_mpfr.cpp`, 256-bit MPFR):
     - `chi_rot =  92`: `1.503048082475332264322066329475553689385781038610305062028101735916169770`
     - `chi_rot =  96`: `1.503048082475332264322066329475553689385781038610305062028101735932887974`
     - `chi_rot = 100`: `1.503048082475332264322066329475553689385781038610305062028101735933670942`
     - `chi_rot = 104`: `1.503048082475332264322066329475553689385781038610305062028101735933818827`
   - Full convergence schedules are shipped in `verify-it-yourself/dual_method_convergence.json`.

2. **Rigorous Finite-Width Collatz-Wielandt Enclosures (Do Not Meet `p1`)**:
   - Complete ordered dihedral $D_W$ orbit vectors are shipped in `verify-it-yourself/full_vec_W16.json` (99 orbits), `full_vec_W18.json` (209 orbits), and `full_vec_W20.json` (455 orbits), cross-checked entry-by-entry against the 25-entry samples in `object/cert_vec_W{16,18,20}.json`.
   - Independently applying the exact periodic hard-square transfer operator $T_W$ in exact integer arithmetic with outward rounding gives:
     - $\lambda_0(16) \in [678.5256693463314967782756777455376209394803130306, 678.5256693463314967782756777455376209394803130307]$ (gap $\le 4 \times 10^{-49}$)
     - $\lambda_0(18) \in [1532.8928359745780825782182464540074889464802903926, 1532.8928359745780825782182464540074889464802903927]$ (gap $\le 2 \times 10^{-48}$)
     - $\lambda_0(20) \in [3463.0398702724103872243989192528108166462281042788, 3463.0398702724103872243989192528108166462281042789]$ (gap $\le 4 \times 10^{-48}$)
   - Exact outward-rounded Calkin-Wilf inequalities yield:
     - $W = 20/16$: $\kappa \in [1.5030478350206217571994246,\; 1.5030480849057569125593737]$ (span $2.4989 \times 10^{-7}$)
     - $W = 20/18$: $\kappa \in [1.5030479948344469221566007,\; 1.5030480849057569125593737]$ (span $9.0071 \times 10^{-8}$)
   - Both intervals share only 5 fractional places (6–7 significant digits), far wider than the 20-decimal `p1` threshold. Partial win `p1` is explicitly dropped.

## Check It Yourself
Run the standalone checker from this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Runtime is under 2 seconds in standard Python 3 with no third-party dependencies. It checks all 64 fractional digits (not just 50) against the real multi-method convergence outputs, independently enumerates all dihedral orbits and applies the exact periodic transfer matrix $T_W$ to all 99 / 209 / 455 components with outward rounding, verifies OEIS A006506 for $n = 1..12$ and the Kramers-Wannier exact benchmark, and runs built-in negative regression checks confirming that deleting an orbit component, presenting `[1.503047835, 1.503048085]` as a 20-place enclosure, or mutating fractional digit 64 all fail.

To re-run the high-precision solvers from `how-we-built-it/`:
```sh
clang++ -O3 -std=c++17 how-we-built-it/ctmrg_hsq_mpfr.cpp -lmpfr -lgmp -o ctmrg_hsq_mpfr && ./ctmrg_hsq_mpfr
clang++ -O3 -std=c++17 how-we-built-it/vumps_hsq_mpfr.cpp -lmpfr -lgmp -o vumps_hsq_mpfr && ./vumps_hsq_mpfr
clang++ -O3 -std=c++17 how-we-built-it/ctmrg_hsq_rot45_mpfr.cpp -lmpfr -lgmp -o ctmrg_hsq_rot45_mpfr && ./ctmrg_hsq_rot45_mpfr
python3 how-we-built-it/baxter_ctm_solver.py
python3 how-we-built-it/cylinder_strip_solver.py
```

## Compared To
- **Status Source**: OEIS Foundation Inc., Online Encyclopedia of Integer Sequences, sequence A085850.
- **Published Literature Record**: Rodney J. Baxter (1999, *Annals of Combinatorics* 3, 191–203, arXiv:cond-mat/9811264) computed 43 fractional digits (`1.5030480824753322643220663294755536893857810`), flagging the last 3 digits (`810`) as uncertain.
- **Live OEIS Entry**: 40 fractional digits (41 significant digits: `1, 5, 0, 3, 0, 4, 8, 0, 8, 2, 4, 7, 5, 3, 3, 2, 2, 6, 4, 3, 2, 2, 0, 6, 6, 3, 2, 9, 4, 7, 5, 5, 5, 3, 6, 8, 9, 3, 8, 5, 7`).
- **Confirmation of Baxter's Flagged Digits (`p3`)**: Fractional digits 41–43 are confirmed as `810`, followed by `386103050620281017359...`.
- **Our Numerical Value**: 64 fractional digits (65 significant digits: `1.5030480824753322643220663294755536893857810386103050620281017359`), extending 24 fractional digits beyond the live OEIS A085850 entry and corroborated independently across CTMRG and VUMPS over three truncation increases each.

## Not Claimed
- We do not claim partial win `p1` (a rigorous 20-decimal enclosure): the width-16..20 Collatz-Wielandt enclosures span $2.50 \times 10^{-7}$ ($W = 20/16$) and $9.01 \times 10^{-8}$ ($W = 20/18$), sharing only 5 fractional places.
- We do not claim proof of transcendence or irrationality of $\kappa$.
- We do not claim exact closed-form algebraic expressions for the hard-square partition function on $\mathbb{Z}^2$.
- We do not claim physical results for models beyond unit activity ($z = 1$) or non-square lattice geometries.

## Credits
- Rodney J. Baxter for the Corner Transfer Matrix variational method (arXiv:cond-mat/9811264).
- N. J. A. Sloane and contributors for OEIS A085850 and A006506.
- Raymond Chan and Andrew Rechnitzer for matrix expansions of independent vertex sets.
- Neil Calkin and Herbert Wilf for transfer matrix boundary eigenvalue methods.
- V3R1T4S multi-agent discovery architecture.
