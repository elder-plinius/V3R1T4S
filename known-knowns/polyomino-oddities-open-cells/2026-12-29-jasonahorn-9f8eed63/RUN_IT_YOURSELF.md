# Verification and reconstruction

Use a fresh POSIX shell in this folder. Check the saved object first (Python 3.8 or later, standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected standard output:

```text
{'k': 67, 'area': 469, 'bbox': [11, 79], 'centre': [0, 0], 'D4': [0, 4]}
PASS
k=67 area=469 dimensions=11x79 centre=(0,0) exact C2
PASS
object sha256: 9f8eed63b112d64ce187244ce79ff159f0a8c1bf7fd0ccb1fa5e8d281793c01a
PASS
```

`mask` encodes rows from top to bottom, separated by `/`; `#` is occupied. Cell centres are integer pairs `[x,y]`, with x rightwards and y downwards. `figure` lists the occupied cells separately; `tiles` lists the partition. `k` is the number of pieces. `centre` gives the rotation centre.

`check.py` tests translations of all eight grid orientations, exact single coverage, odd count, connectedness and the symmetries of the union. Its D4 indices 0 and 4 stand for identity and a half turn. `raster.py` uses seven times the displacement from a tile's centroid, cell multiplicities and reversal of opposite rows. The two geometry tests run before the digest check. This checks existence without redoing the search. The historical table label is a separate check: match the grid mask to the icon described in `the-record-we-beat/TABLE.md`.

To reconstruct the same bytes independently of the saved coordinates, with Python and g++ supporting C++17:

```sh
python3 -B how-we-built-it/rebuild.py
```

Expected:

```text
67 tiles; 9259 bytes; 9f8eed63b112d64ce187244ce79ff159f0a8c1bf7fd0ccb1fa5e8d281793c01a
Identical reconstruction: PASS
```

The script builds in a temporary folder, checks the digest of the intermediate result, applies the local reduction, retains solver order for untouched pieces, appends the new piece, sorts the cells in each tile and in the whole figure, serializes the five JSON fields and compares bytes without overwriting the certificate. It runs the following compilation and winning search (also usable directly in a fresh folder containing the package):

```sh
g++ -std=c++17 -O2 how-we-built-it/band.cpp -o strip
./strip '#./##/#./##/.#' 11 40 90000000 1700000 1
```

Here the integers give width, maximum distance from the middle row, total visit budget, per-seed budget and branching mode. This particular program is for the supplied bounded parameters and shape, not a general exclusion engine. The first diagnostic row ends in `hit=69` and includes variable CPU time. Ignore it for reconstruction. Subsequent rows contain seven coordinate pairs each. To repeat the preceding two unsuccessful trials, use the same command with masks `#./#./##/.#/##` and `#./##/.#/.#/##` in that order. The original preregistration applies to the whole screening order, but only this one cell is submitted.

The 69 rows are an intermediate, not the submitted tiling. Rebuild numbers them from 0. In the union of rows 24 and 26, remove the half-turn of row 23. Keep the remaining seven cells as one replacement tile. Discard rows 23, 24 and 26 and append the replacement. This reconstructs the 67 rows without needing the old coordinate file. The original preregistration is unchanged; `how-we-built-it/PREREG.v2.md` documents the retrospective simplification and verification protocol.
