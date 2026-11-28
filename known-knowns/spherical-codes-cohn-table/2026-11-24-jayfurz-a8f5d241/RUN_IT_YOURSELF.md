# Run it yourself

In a fresh shell, from this folder. Needs python3 with mpmath (PYTHON=... selects another interpreter).

```sh
sh verify-it-yourself/run_checks.sh
```

Expected: the lines of check_p3.py (T1 and T2c are reported as not checked here, because the table's pages and the
posted coordinates are not in the package), then `CHECK_P3: PASS` and a last line `PASS`. The real output is in
`verify-it-yourself/RECEIPTS.md`.

To rebuild the object from the posted coordinates (needs python-flint and numpy as well; about half an hour of
lattice search on one core): see `how-we-built-it/README.md`
(`sh code/build_claim.sh . 3 36 200 7500 17000 eq` in a folder with code/ and the table's files in data/).
