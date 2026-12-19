# Check and optionally replay

From this directory, run:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected final line: `PASS`. This checks 15,132 words, length 26, weight 12, uniqueness, and all pairwise Hamming distances ≥ 6.

The search is optional and stochastic. The exact run parameters and log are under `how-we-built-it/`. The archived run continued snapshots from an earlier job, which are not included; replaying from the 15,131-word input may reach a different result. Native replay needs GCC-compatible C/C++ compilers, OpenMP, Python 3, numpy and the solver requirements listed in `how-we-built-it/requirements.txt`, plus about 200 GiB of RAM.
