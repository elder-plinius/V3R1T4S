# Run it yourself

## Check the object

From this folder, in a fresh shell (Python 3 standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. The checker reads the 512 numbers of `object/4x64_v3z4.txt` (256 real parts vector by vector, then
256 imaginary parts) as exact rationals, takes the largest squared normalised overlap over all 2016 pairs, and requires its
square root to be at least 1e-8 below the table value and the best other public file, and not below the lower bound. A copy with
one changed coordinate must be rejected.

## Search again

Needs Python 3 with the packages in `how-we-built-it/requirements.txt`:

```sh
cd how-we-built-it && python3 find_packing.py out.txt 75 7 3
```

This starts from random points. It does not rebuild the identical file. In our test it passed below 0.68477 after 24 seconds and
ended at 0.684734. The packaged object came from the same three stages run longer, followed by `polish.py`.
