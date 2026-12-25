# Run it yourself

## Check the object

From this folder, in a fresh shell (Python 3 standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The checker reads the 238 numbers of `object/7x17_zthr.txt` (119 real parts vector by vector, then
119 imaginary parts) as exact rationals, takes the largest squared normalised overlap over all 136 pairs, and requires its
square root to be at least 1e-8 below the table value and the best other public file, and not below the lower bound. A copy with
one changed coordinate must be rejected.

## Rebuild the packing

Needs Python 3 with the packages in `how-we-built-it/requirements.txt`, under a minute, nearly all of it compilation:

```sh
cd how-we-built-it && python3 random_newton.py rebuild 7 17 3 5850 out.txt
```

On our machine this prints coherence 0.2988217096505 and writes a file with the same sha256 as the object, on every run. It is random
start 5850 of seed 3. On another machine or library version the rounding, and so possibly the end point, may differ.
