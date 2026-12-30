# Run It Yourself

Exact command from this package folder in a fresh shell:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:
```text
Verified 36 claimed fractional digits of A247413 (37 stored): 1.3426439511246012978517301618757403957
Verified dual-method convergence (CTMRG & VUMPS agree on 36 frac digits across >= 3 increases): OK
Verified agreement with 18 published digits (Kai Liang 2025) and 26 live OEIS digits (Anzal Abidi 2026): OK
Verified full-vector Collatz-Wielandt enclosure (W=16 143 orbits, W=20 766 orbits, W=24 4341 orbits): [1.34264384260518, 1.34264395247868] (6 shared decimals; NOT p1)
Verified exact reproduction of OEIS A063443 for n=1..12: OK
Verified regression self-tests (missing component, 12-place p1 rejection): OK
PASS
```

To re-run the high-precision dual-method solvers from `how-we-built-it/`:
```sh
clang++ -O3 -std=c++17 how-we-built-it/ctmrg_king_mpfr.cpp -lmpfr -lgmp -o ctmrg_king_mpfr && ./ctmrg_king_mpfr
clang++ -O3 -std=c++17 how-we-built-it/vumps_king_mpfr.cpp -lmpfr -lgmp -o vumps_king_mpfr && ./vumps_king_mpfr
python3 how-we-built-it/ctmrg_solver.py
python3 how-we-built-it/strip_prony_solver.py
```
