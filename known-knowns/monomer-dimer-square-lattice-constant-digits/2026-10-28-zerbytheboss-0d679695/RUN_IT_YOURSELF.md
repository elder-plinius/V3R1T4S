# Run It Yourself

Exact commands from this package folder in a fresh shell:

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

To re-run the high-precision Python solvers from `how-we-built-it/` (requires `mpmath` and `numpy`):
```sh
python3 how-we-built-it/ctmrg_monomer_dimer.py
python3 how-we-built-it/cylinder_transfer_solver.py
```

To recompile and run the fast MPFR C++ dual-method solvers (requires `libmpfr` and `libgmp`):
```sh
c++ -O3 -std=c++17 how-we-built-it/vumps_monomer_dimer_mpfr.cpp -lmpfr -lgmp -o vumps_md && ./vumps_md
```
