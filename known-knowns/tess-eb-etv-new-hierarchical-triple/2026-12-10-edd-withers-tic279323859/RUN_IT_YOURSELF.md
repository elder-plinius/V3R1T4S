# Run It Yourself

Reproduce the blind global period search (`400–6000 d`), 8-parameter weighted Keplerian LTTE fit with Jacobian uncertainties, alias rejection table, `>10σ` test, and elapsed-vs-sampled phase coverage audit purely from `object/eclipse_times.csv`:

```bash
bash verify-it-yourself/run_checks.sh
```

Runs `verify-it-yourself/fit_and_verify_etv.py` (pure NumPy, ~2 s, reads `object/eclipse_times.csv` only for fitting) followed by `verify-it-yourself/verify_etv.py`. Expected final line: `PASS`.
