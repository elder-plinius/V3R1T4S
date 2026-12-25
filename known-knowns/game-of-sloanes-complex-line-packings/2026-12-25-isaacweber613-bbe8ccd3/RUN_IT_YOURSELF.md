# Run it yourself

## Check the object

From this folder, in a fresh shell (Python 3 standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The checker reads the 2560 numbers of `object/16x80_zsix.txt` (1280 real parts vector by vector, then
1280 imaginary parts) as exact rationals, takes the largest squared normalised overlap over all 3160 pairs, and requires its
square root to be at least 1e-8 below the table value and the best other public file, and not below the lower bound. A copy with
one changed coordinate must be rejected.

## Rebuild the packing

Needs Python 3 with the packages in `how-we-built-it/requirements.txt`, about 30 seconds on one thread:

```sh
cd how-we-built-it && mkdir -p out && ONLY=38 TH=1 REST=12 STEPS=200 python3 abel.py out 5 261 16 80 0.2346256774859 16
```

On our machine this gives 0.2342348771 from random starting points. It is the same packing before the last polish, which
took it to 0.2342346774. Floating-point differences between machines may lead the search elsewhere.
