# Independent replay

From the package root in a fresh shell on a Unix system, run

```sh
sh verify-it-yourself/run_checks.sh
```

Expect final line `PASS`. The checker reads the complete board directly with Python 3. Expect zero attacking pairs and zero missed demands.

## Rebuild in a scratch copy

Use Python 3.12 and C++17 with assertions. For identical randomized generation use Apple Clang 21 with libc++ as in the original run. Other standard libraries may shuffle differently. The partition itself is independent of the random number implementation.

```sh
cp -R how-we-built-it rebuild
cd rebuild
mkdir -p data
c++ -O3 -std=c++17 attempts/packing/code/rows.cpp -o rows
./rows 12 8 7 8
c++ -O3 -std=c++17 attempts/cover/code/rotate.cpp -o rotate
./rotate 2 943 25000 19 100000 regenerated.txt
python3 -B literal.py 12 19 regenerated.txt
python3 -B lines.py 12 19 regenerated.txt
cmp regenerated.txt ../object/board.txt
```

The four panel decisions are frozen. Paths in them describe the local review layout. Raw web pages, third-party tables, local build products and scratch copies are omitted. Links to omitted snapshots in the panel files refer to the review archive. For the public originals, match their filenames in [the source receipts](panel/novelty-files/receipts.jsonl). The verification command above does not use these resources.
