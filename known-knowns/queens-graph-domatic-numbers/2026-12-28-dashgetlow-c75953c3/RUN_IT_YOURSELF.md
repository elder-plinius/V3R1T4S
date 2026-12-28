# Reproduction from the package root

Use a fresh shell with Python 3.9 or later and assertions enabled. Both checks below end with PASS. The first is self-contained and covers the complete exact value. It enumerates all small teams directly from the board geometry. It needs no solver or catalogue.

```sh
sh verify-it-yourself/run_checks.sh
```

For the additional solver layer, install compatible CaDiCaL and DRAT-trim binaries on your PATH. The following regenerates and hashes all direct CNFs in a temporary directory. It solves the reversible positive controls, decodes them, rechecks the original clauses and geometry, then verifies the included and fresh negative proofs. Run after the geometry check because the short formulas use census consequences. See [receipts](verify-it-yourself/RECEIPTS.md).

```sh
python3 -B how-we-built-it/solver_replay.py "$(command -v cadical)" "$(command -v drat-trim)"
```

To rebuild the grid using the original randomized search order use Apple Clang with libc++ and C++17. Other standard libraries can permute the shuffle differently. Work in a new temporary folder.

```sh
set -eu
src="$PWD/how-we-built-it"
tmp=$(mktemp -d)
clang++ -O3 -std=c++17 "$src/attempts/packing/code/pivot.cpp" -o "$tmp/pivot"
clang++ -O3 -std=c++17 "$src/attempts/packing/code/rows.cpp" -o "$tmp/rows"
clang++ -O3 -std=c++17 "$src/attempts/cover/code/orbit.cpp" -o "$tmp/orbit"
(
 cd "$tmp"
 mkdir data
 ./rows 13 7 7
 ./pivot 13 9
 cmp data/n13-k7.bin data/pivot-13-7.bin
 ./orbit 4 131341 10000000 10000 regenerated.txt
 cmp regenerated.txt "$src/../object/board.txt"
)
```

The panel reports are verbatim local reviews. Their paths refer to the frozen local claim. The grid is object/board.txt and the direct generating code and two short traces are in how-we-built-it/. The optional supplementary interval replays used larger local files. Neither they nor the local reviewer work directories are dependencies of either package check.
