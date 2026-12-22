# Verification receipts (2026-12-22T12:58:38Z)

`sh verify-it-yourself/run_checks.sh` run via `check_mdz_package.py` with `V3R1T4S_PYTHON` selecting each interpreter path:
- Complete path: `env/uip/bin/python` (Python 3.12 with NumPy; exit 0)
- Bare path: temporary `venv` `bin/python3` without NumPy (`with_pip=False`; exit 2)

## With NumPy (`env/uip/bin/python`, exit 0)

```
integrity: all files match SHA256SUMS
N 223 energy -593.9241448883 gradient_norm 9.714e-10 table -590.518248 margin -3.405897
hessian: zero_modes 6 negative_modes 0 lambda7 5.9591
energy/gradient/margin/hessian OK
PASS
```

## Without NumPy (bare `venv` `bin/python3`, exit 2)

```
integrity: all files match SHA256SUMS
N 223 energy -593.9241448883 gradient_norm 9.714e-10 table -590.518248 margin -3.405897
INCOMPLETE: NumPy unavailable; Hessian not checked
FAIL
```
