# Run It Yourself — Certified 37-Equilibrium 4-Player Binary-Action Game

## 1. Verify the Certificate and Run Independent Enumeration
From this package directory:

```sh
sh verify-it-yourself/run_checks.sh
```

This runs both `verify-it-yourself/check_equilibria.py` and the independent general multilinear lex-Gröbner support enumerator `verify-it-yourself/independent_enumerate.py` (which reads only `object/payoff_table_64.json`, without using the product or derangement structure) in $< 0.5$ seconds using only the Python 3 standard library (`json`, `fractions`, `itertools`, `math`).
The recorded output of `independent_enumerate.py` is saved in `verify-it-yourself/independent_enumerator_output.txt`, and the final line of `run_checks.sh` is:
```text
PASS
```

## 2. Rebuild the Objects from Scratch
To re-run the product-game exact rational support solver from `how-we-built-it/`:

```sh
python3 how-we-built-it/solve_exact_support.py
```

This regenerates:
- `object/certified_37_equilibria.json`
- `object/payoff_table_64.json`
