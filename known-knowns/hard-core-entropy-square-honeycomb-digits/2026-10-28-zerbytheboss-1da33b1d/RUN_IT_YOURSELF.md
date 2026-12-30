# Run It Yourself

## 1. Quick Verification (< 2s)
Run the standalone certificate verifier in standard Python 3 (no third-party dependencies):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:
```text
Verified 64 fractional digits (65 significant digits) of A085850: 1.5030480824753322643220663294755536893857810386103050620281017359
Verified dual-method convergence (both methods agree on 64 frac digits across >= 3 increases): OK
Verified agreement with 40 published OEIS A085850 fractional digits and Baxter's flagged digits 41-43 = '810' (p3): OK
Verified full-vector Collatz-Wielandt enclosures (W=16 99 orbits, W=18 209 orbits, W=20 455 orbits): 20/16=[1.5030478350206, 1.5030480849057] (span 2.50e-7), 20/18=[1.5030479948344, 1.5030480849057] (span 9.01e-8) (NOT p1)
Verified exact reproduction of OEIS A006506 for n=1..12 and Kramers-Wannier benchmark: OK
Verified regression self-tests (missing component, 20-place p1 rejection, digit-64 mutation): OK
PASS
```

## 2. Full High-Precision Rebuilding
Requires `clang++` with MPFR/GMP (for the 256-bit solvers) or Python 3 with `mpmath` and `numpy`:

```sh
clang++ -O3 -std=c++17 how-we-built-it/ctmrg_hsq_mpfr.cpp -lmpfr -lgmp -o ctmrg_hsq_mpfr && ./ctmrg_hsq_mpfr
clang++ -O3 -std=c++17 how-we-built-it/vumps_hsq_mpfr.cpp -lmpfr -lgmp -o vumps_hsq_mpfr && ./vumps_hsq_mpfr
clang++ -O3 -std=c++17 how-we-built-it/ctmrg_hsq_rot45_mpfr.cpp -lmpfr -lgmp -o ctmrg_hsq_rot45_mpfr && ./ctmrg_hsq_rot45_mpfr
python3 how-we-built-it/baxter_ctm_solver.py
python3 how-we-built-it/cylinder_strip_solver.py
```
