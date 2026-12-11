# Run it yourself

From this package folder, in a fresh shell, with Python 3 and a C compiler:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
window: 97
shapes: [(0, 1, 7)]
homothets checked: 624
monochromatic homothets: 0
PASS
```

A second, independent C checker is inside the same script; its last line is also
`PASS`.  It builds a temporary binary and removes it again.

## How the object was built

`how-we-built-it/walk_hg.c` is the weighted min-conflicts walker, `gen_1d.py`
builds the 3-uniform NAE instance for the shape, and `push_1d.py` pushes the window
upward.  The command used was:

```sh
python3 push_1d.py 0,1,7 87 140 3 4 10
```

which found colourings for every window up to 97 and stopped at 98.
`object/colouring_97.txt` is one of the seed outputs.

## Calibration

The same two checkers accept the paper's own 86-cell `{0,1,7}` witness from
Appendix D (486 homothets, 0 monochromatic), which reproduces the published
`>= 87`.  That witness is not shipped here (it is in the paper); the sentence is
enough to see that the checker is not tuned to our object.
