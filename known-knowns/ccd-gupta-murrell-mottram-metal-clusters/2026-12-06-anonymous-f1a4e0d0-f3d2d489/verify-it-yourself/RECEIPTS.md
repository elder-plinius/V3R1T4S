# Receipts (real output, 2026-12-06T07:25:12Z, macOS, Python 3.12.4 numpy 2.0.2 scipy 1.13.1)

```
$ sh verify-it-yourself/run_checks.sh
integrity: all files match SHA256SUMS
energy (40-digit Decimal): -143.291815546715869 eV
|E - claimed| = 1.307e-13 eV
gradient max-norm: 1.187e-12 (needs < 1e-10)
table row N = 107: -143.279843; margin 0.011972547 eV (needs >= 1e-4)
Hessian: 6 near-zero modes, 0 negative, 7th smallest |lambda| 0.0968
note: V3R1T4S_POSTED_107 not set; the posted-file polish check was skipped (see the-record-we-beat/TABLE.md)
PASS
```

With V3R1T4S_POSTED_107 set to CCD Gupta/Zn/points member 107, the run additionally printed:
```
polished posted 107: -143.279843019 eV; above the object by 0.011972528 eV (needs >= 1e-4)
```
