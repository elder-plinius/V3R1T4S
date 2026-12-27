# Receipts (real output, 2026-12-18T19:49Z, Linux, Python 3.13.5, numpy 2.5.5)

```
$ sh verify-it-yourself/run_checks.sh
integrity: all files match SHA256SUMS
object sha256: 42d9442cc09c1742cb6a535a7cb9e7831c4c0658fcb8b9740678dadfc6153df1 (matches the claimed object)
object atoms: 138
energy (40-digit Decimal): -353.652112900508000000
|E - claimed| = 0.000e+00
gradient 2-norm (40-digit Decimal): 1.0032e-24 ; max-norm 2.6198e-25 (needs < 1e-10)
Hessian 414x414 (step 1e-5): 6 near-zero modes (|lambda| < 1e-6), 0 negative; 7th eigenvalue 6.860908
Hessian step 1e-4: 6 near-zero modes, 0 negative
min interatomic distance 1.006270; connected components 1
table row mDzugutov N = 138: -353.530975; margin table - object = 0.121137901 (needs >= 1e-4)
note: no posted CCD point file given; the posted-file polish check was skipped
      (pass it as the second argument, or set V3R1T4S_POSTED_138; see the-record-we-beat/TABLE.md)
PASS
```
Exit code 0.

With V3R1T4S_POSTED_138 set to the CCD mDzugutov point file 138, the run additionally printed:
```
posted CCD point file sha256: 81ff778fd0127402b01115124c29298914de1336c687f30b1d1dbf4d6012bd29 (matches the 2026-12-18 fetch)
posted 138 as published: E = -353.530975423400 (numpy)
posted 138 polished (numpy L-BFGS): E = -353.530975473714; gradient 2-norm 1.878e-09; above the object by 0.121137427 (needs >= 1e-4)
```
and ended with PASS, exit code 0.
