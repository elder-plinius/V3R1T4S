# Verification receipts (2026-12-22T02:17:26Z)

`sh verify-it-yourself/run_checks.sh` with `V3R1T4S_PYTHON` selecting each interpreter.

## Python 3.12.4 with NumPy 2.0.2 (exit 0)

```
integrity: all files match SHA256SUMS
N 195 energy -515.4437403990 gradient_norm 2.259e-13 table -513.275944 margin -2.167796
hessian: zero_modes 6 negative_modes 0 lambda7 6.0718
energy/gradient/margin/hessian OK
PASS
```

## Python 3.12.4 without NumPy (fresh venv, exit 2)

```
integrity: all files match SHA256SUMS
N 195 energy -515.4437403990 gradient_norm 2.259e-13 table -513.275944 margin -2.167796
INCOMPLETE: NumPy unavailable; Hessian not checked
FAIL
```
