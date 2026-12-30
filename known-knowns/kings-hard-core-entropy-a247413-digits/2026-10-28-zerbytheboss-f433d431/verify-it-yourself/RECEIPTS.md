# Verification Receipts — `kings-hard-core-entropy-a247413-digits`

- Command: `sh verify-it-yourself/run_checks.sh`
- Runtime: ~1.3s (Python 3 stdlib only; no third-party packages required)
- Result: `PASS` (exit code `0`)
- Observed stdout:
```text
Verified 36 claimed fractional digits of A247413 (37 stored): 1.3426439511246012978517301618757403957
Verified dual-method convergence (CTMRG & VUMPS agree on 36 frac digits across >= 3 increases): OK
Verified agreement with 18 published digits (Kai Liang 2025) and 26 live OEIS digits (Anzal Abidi 2026): OK
Verified full-vector Collatz-Wielandt enclosure (W=16 143 orbits, W=20 766 orbits, W=24 4341 orbits): [1.34264384260518, 1.34264395247868] (6 shared decimals; NOT p1)
Verified exact reproduction of OEIS A063443 for n=1..12: OK
Verified regression self-tests (missing component, 12-place p1 rejection): OK
PASS
```
- Frozen `object/` SHA-256 verification:
  - `object/a247413_certified_digits.txt`: `f433d431f194dc3885e9309d8994e70c2241b50b4ee5fbb8ffb8430948f4ee42`
  - `object/cert_vec_W16.json`: `226ec11540503c0781db2a6f2637f12563038de835fd1fc60bcbb3f8d134aa3c`
  - `object/cert_vec_W20.json`: `431e24ba1cc506e6fe5ccdbfc053837110dd957e3f16f86701edabea4b7f76f8`
  - `object/cert_vec_W24.json`: `00f49bcbf50d9a029f8f9fc7cf409a8b1f58b562979d5c2f49c02c87f062abf5`
