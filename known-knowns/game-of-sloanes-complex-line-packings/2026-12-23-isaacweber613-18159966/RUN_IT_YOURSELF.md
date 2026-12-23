# Run it yourself

## Check the object

From this folder, in a fresh shell (Python 3 standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The checker reads the 224 numbers of `object/7x16_zthr.txt` (112 real parts vector by vector, then
112 imaginary parts) as exact rationals, takes the largest squared normalised overlap over all 120 pairs, and requires its
square root to be at least 1e-8 below the table value and the best other public file, and not below the lower bound. A copy with
one changed coordinate must be rejected.

## Rebuild the packing

Needs Python 3 with the packages in `how-we-built-it/requirements.txt`, under a minute, nearly all of it compilation:

```sh
cd how-we-built-it && python3 sym_newton.py rebuild 7 16 1 753 out.txt 3
```

On our machine this prints coherence 0.2927724917910 and writes a file with the same sha256 as the object, on every run. It is random
start 753 of seed 1. One reviewer, with other versions of Python, numpy and numba, got the same packing in a different basis, so with
another sha256.
