# Verification receipts (2026-12-22T02:17:26Z)

`sh verify-it-yourself/run_checks.sh` with `V3R1T4S_PYTHON` selecting each interpreter.

## Python 3.12.4 with NumPy 2.0.2 (exit 0)

```
integrity: all files match SHA256SUMS
N 231 energy -616.7714560237 gradient_norm 2.954e-13 table -613.502734 margin -3.268722
hessian: zero_modes 6 negative_modes 0 lambda7 5.4255
energy/gradient/margin/hessian OK
PASS
```

## Python 3.12.4 without NumPy (fresh venv, exit 2)

```
integrity: all files match SHA256SUMS
N 231 energy -616.7714560237 gradient_norm 2.954e-13 table -613.502734 margin -3.268722
INCOMPLETE: NumPy unavailable; Hessian not checked
FAIL
```
