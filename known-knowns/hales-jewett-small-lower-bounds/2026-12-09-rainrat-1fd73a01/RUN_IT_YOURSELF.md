# Run it yourself

From this package folder, in a fresh shell, with Python 3 and a C compiler:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output:

```
window: 100
shapes: [(0, 2, 7)]
homothets checked: 665
monochromatic homothets: 0
PASS
```

A second, independent C checker is also included:

```sh
cc -O2 -o check_1d verify-it-yourself/check_1d.c
./check_1d 100 object/colouring_100.txt 0,2,7
```

Expected last line: `PASS`.

## How the object was built

`how-we-built-it/walk_hg.c` is the weighted min-conflicts walker; `gen_1d.py`
builds the 3-uniform NAE instance for the shape; `push_1d.py` pushes the window
upward.  The command used was:

```sh
python3 push_1d.py 0,2,7 87 140 3 4 10
```

which found colourings for every window up to 100 and stopped at 101.
`object/colouring_100.txt` is one of the seed outputs.
