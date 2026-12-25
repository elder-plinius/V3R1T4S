# Run it yourself

## Check the object

From this folder, in a fresh shell (Python 3 standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The checker reads the 252 numbers of `object/7x18_zthr.txt` (126 real parts vector by vector, then
126 imaginary parts) as exact rationals, takes the largest squared normalised overlap over all 153 pairs, and requires its
square root to be at least 1e-8 below the table value and the best other public file, and not below the lower bound. A copy with
one changed coordinate must be rejected.

## Rebuild the packing

Needs Python 3 with the packages in `how-we-built-it/requirements.txt`, under a minute on one thread:

```sh
cd how-we-built-it
python3 orbit_search.py out.txt 7 18 3 0,0,0,1,1,2,2 3718082 24 150 0.3040927083
python3 -c "from polish import *; X=load('out.txt',7,18); print('%.12f' % coh(polish(X,40)))"
```

On our machine the first command gives 0.3040861046 from random starting points, and the second 0.304086075501. The public value on
the command line is only a cutoff to stop bad starts early. Floating-point differences between machines may lead the search elsewhere.
