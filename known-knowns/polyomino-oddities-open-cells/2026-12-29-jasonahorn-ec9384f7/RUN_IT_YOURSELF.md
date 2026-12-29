# From the package directory, in a fresh shell

```sh
sh verify-it-yourself/run_checks.sh
```

Python 3 standard library. No setup, build or network. Expect a connected 15 × 17 box with 119 occupied cells and stabilizer `turn0,turn180`, digest `ec9384f7a6c6cf15347ff07790043b54dc31ef0a64052e23284f9a6160d74157`, then `PASS`. A second implementation uses row masks, contacts, oriented edges, signed corners and moments. Its last line is also `PASS`. See [actual output](verify-it-yourself/RECEIPTS.md).

In `object/square-hit.json`, coordinates are integer cell centres `[x,y]`. `figure` is the whole set; `tiles` partitions it. Read the mask with x increasing right and y down. Each tile can be translated, rotated or reflected. Test the union under `(x,y) → (−x,−y)`. A grid figure's boundary directions force any other isometry to permute the two coordinate axes up to signs. Its centroid must be fixed. This leaves just eight linear parts to check.

## Rebuild precisely this recorded item (optional)

```sh
python3 -B how-we-built-it/rebuild.py object/square-hit.json rebuilt.json
```

Use an unused output filename, Python 3 without optimization, a writable temporary directory and GNU g++ with C++17 (tested with g++ 13.3.0). This writes only after checking byte equality. The script creates a temporary binary using the equivalent of:

```sh
g++ -std=c++17 -march=native -O3 -Wall -Wextra -Wpedantic -o core how-we-built-it/core.cpp
./core '#../###/.#./##.' 17 17 41 80000000 1
```

The last command prints the raw tile list after a status line. The script serializes it as the original JSON, preserving tile order. Expect `nodes=71575838`, `hit=17`, 2230 bytes and `PASS`; CPU time varies. Omitting `rebuilt.json` makes this a comparison only. Verification does not rely on the generator, node count or choice of box.

## Check the table snapshot (optional, separate from the geometry)

If you have the three public inputs `hex.html`, `hep.html`, `7ounsz.png` described in [the table record](the-record-we-beat/table.md), place them in a directory named `snapshot` and run:

```sh
python3 -B verify-it-yourself/snapshot.py snapshot
```

This first checks all three recorded digests, then verifies the section labels and icon. Expect `Unsolved #../###/.#./##. at 682 1` and a final `PASS`. A changed file calls for a new table check, not an inference about the new value. No program in this package accesses the network.
