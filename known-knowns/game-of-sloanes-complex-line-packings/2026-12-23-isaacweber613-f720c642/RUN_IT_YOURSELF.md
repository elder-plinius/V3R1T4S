# Run it yourself

## Check the object

From this folder, in a fresh shell (Python 3 standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The checker reads the 308 numbers of `object/7x22_zthr.txt` (154 real parts vector by vector, then
154 imaginary parts) as exact rationals, takes the largest squared normalised overlap over all 231 pairs, and requires its
square root to be at least 1e-8 below the table value and the best other public file, and not below the lower bound. A copy with
one changed coordinate must be rejected.

## Rebuild the packing

Needs Python 3 with the packages in `how-we-built-it/requirements.txt`, under a minute on one thread:

```sh
cd how-we-built-it
python3 orbit_search.py out.txt 7 22 3 0,0,0,1,1,2,2 3722222 24 150 0.3212470867
python3 -c "from polish import *; X=load('out.txt',7,22); print('%.12f' % coh(polish(X,40)))"
```

On our machine the first command gives 0.3210488203 from random starting points, and the second 0.321048703997 (1.5e-9 above the object, which came from the same seed with cached compiled code and different rounding). The public value on
the command line is only a cutoff to stop bad starts early. Floating-point differences between machines may lead the search elsewhere.
