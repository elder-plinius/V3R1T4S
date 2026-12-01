# Run It Yourself

Exact commands from this package folder in a fresh shell (Python 3.8+ standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:
```text
Running verification for unit-demand-lottery-vs-item-pricing-gap...
Calibration (CMS n=64): R = 2.164275, R/D = 1.082138 > 1.073 -> PASS
Solution Instance (n=50000, S=4.6): R = 2.2781399836552, D = 2.0, R/D = 1.1390699918276 > 1+ln(2)/5 by +4.40555716e-4 -> PASS
SUCCESS: ALL CHECKS PASSED
PASS
```

To re-run the exploratory discovery scripts in `how-we-built-it/` (which require `numpy` and `scipy`):
```sh
python3 how-we-built-it/lens1_cms_and_p1.py
python3 how-we-built-it/lens2_discovery_and_certificate.py
```

Requirements for `verify-it-yourself/run_checks.sh`:
- Python 3.8+ standard library only (`decimal`, `fractions`, `json`, `os`, `sys`).
