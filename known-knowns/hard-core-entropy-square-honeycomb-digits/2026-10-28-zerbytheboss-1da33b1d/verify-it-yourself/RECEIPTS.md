# Verification Receipts — `hard-core-entropy-square-honeycomb-digits`

- Command: `sh verify-it-yourself/run_checks.sh`
- Runtime: ~0.26s (Python 3 stdlib only; no third-party packages required)
- Result: `PASS` (exit code `0`)
- Observed stdout:
```text
Verified 64 fractional digits (65 significant digits) of A085850: 1.5030480824753322643220663294755536893857810386103050620281017359
Verified dual-method convergence (both methods agree on 64 frac digits across >= 3 increases): OK
Verified agreement with 40 published OEIS A085850 fractional digits and Baxter's flagged digits 41-43 = '810' (p3): OK
Verified full-vector Collatz-Wielandt enclosures (W=16 99 orbits, W=18 209 orbits, W=20 455 orbits): 20/16=[1.5030478350206, 1.5030480849057] (span 2.50e-7), 20/18=[1.5030479948344, 1.5030480849057] (span 9.01e-8) (NOT p1)
Verified exact reproduction of OEIS A006506 for n=1..12 and Kramers-Wannier benchmark: OK
Verified regression self-tests (missing component, 20-place p1 rejection, digit-64 mutation): OK
PASS
```
- Frozen `object/` SHA-256 verification:
  - `object/a085850_certified_digits.txt`: `1da33b1d8917cde3d420c86b88927dd32e87ea37458e4a7bf81c0ec3914c4a38`
  - `object/cert_vec_W16.json`: `2dfc3c44fb6aa027daf3b190aef781af447848215cf28ddf0b33e3a0cc68e57f`
  - `object/cert_vec_W18.json`: `8cfa9aeba1e5356b161cbd3e2f106a50c28c89790563dec8d54006b7eef56be5`
  - `object/cert_vec_W20.json`: `b4ffe7473781f67ad28bee52ae966e799511e6a09d792ddfb77f819c62e32ee5`
