# Run it yourself

## Check the object

From this folder, in a fresh shell (Python 3 standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The checker reads the 294 numbers of `object/7x21_zthr.txt` (147 real parts vector by vector, then
147 imaginary parts) as exact rationals, takes the largest squared normalised overlap over all 210 pairs, and requires its
square root to be at least 1e-8 below the table value and the best other public file, and not below the lower bound. A copy with
one changed coordinate must be rejected.

## Rebuild the packing

Needs Python 3 with the packages in `how-we-built-it/requirements.txt`, under a minute on one thread:

```sh
cd how-we-built-it
python3 orbit_search.py out.txt 7 21 3 0,0,0,1,1,2,2 3721173 24 150 0.3171340768
python3 -c "from polish import *; X=load('out.txt',7,21); print('%.12f' % coh(polish(X,40)))"
```

On our machine the first command gives 0.3170172102 from random starting points, and the second 0.317017089686. The public value on
the command line is only a cutoff to stop bad starts early. Floating-point differences between machines may lead the search elsewhere.
