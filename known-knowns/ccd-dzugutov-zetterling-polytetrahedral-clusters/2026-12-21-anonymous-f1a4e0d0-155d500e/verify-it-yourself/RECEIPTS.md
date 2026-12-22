# Verification receipts (2026-12-22T02:28:47Z)

`sh verify-it-yourself/run_checks.sh` with `V3R1T4S_PYTHON` selecting each interpreter.

## Python 3.12.4 with NumPy 2.0.2 (exit 0)

```
integrity: all files match SHA256SUMS
N 246 energy -658.3523668105 gradient_norm 3.042e-13 table -654.400741 margin -3.951626
hessian: zero_modes 6 negative_modes 0 lambda7 5.1626
energy/gradient/margin/hessian OK
PASS
```

## Python 3.12.4 without NumPy (fresh venv, exit 2)

```
integrity: all files match SHA256SUMS
N 246 energy -658.3523668105 gradient_norm 3.042e-13 table -654.400741 margin -3.951626
INCOMPLETE: NumPy unavailable; Hessian not checked
FAIL
```
