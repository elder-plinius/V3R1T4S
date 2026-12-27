# Independent replay

From the package root in a fresh shell on a Unix system, run

```sh
sh verify-it-yourself/run_checks.sh
```

Expect final line `PASS`. The checker compiles the standalone enumeration, runs it with assertions, checks the counts and compares all eight remainders. To rebuild the remainder file independently, run

```sh
c++ -std=c++17 -O3 verify-it-yourself/geometry.cpp -o geometry
./geometry > enumeration.log && grep '^tail ' enumeration.log | LC_ALL=C sort > regenerated.txt
cmp regenerated.txt object/remainders.txt
```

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
cmp regenerated.txt candidates/half19.txt
```

## Separate SAT and DRAT replay

Continue from `rebuild` in the same shell. Use a little-endian system with 32-bit int, the [CaDiCaL 2.1.3 release](https://github.com/arminbiere/cadical/tree/rel-2.1.3) and [DRAT-trim](https://github.com/marijnheule/drat-trim) installed as `tools/cadical` and `tools/drat-trim` in that folder. Use the included control board even if the local library shuffles differently. In that case skip both rotate invocations and comparisons with regenerated boards. The reduced formulas for twenty use no seed restriction.

```sh
c++ -std=c++17 -O3 attempts/packing/code/pivot.cpp -o pivot
c++ -std=c++17 -O3 attempts/packing/code/clique.cpp -o clique
c++ -std=c++17 -O3 attempts/packing/code/family.cpp -o family
c++ -std=c++17 -O3 attempts/cover/code/residual.cpp -o residual
c++ -std=c++17 -O3 attempts/cover/code/rotate.cpp -o rotate
c++ -std=c++17 -O3 proof/B/pairs.cpp -o pairs
./pivot 12 8
cmp data/n12-k7.bin data/pivot-12-7.bin
cmp data/n12-k8.bin data/pivot-12-8.bin
./rotate 2 943 25000 19 100000 attempts/cover/half19.txt
cmp candidates/half19.txt attempts/cover/half19.txt
./clique 16 0 105 0 attempts/packing/A16.bin
./residual attempts/packing/A16.bin proof/A/supports.txt 11
./family data/pivot-12-7.bin attempts/packing/tiny.txt 3 190
./family data/pivot-12-7.bin attempts/packing/B16.txt 16 840
python3 -B attempts/packing/code/compare.py
./pairs
python3 -B proof/A/controls.py
python3 -B proof/A/table.py whole19 slice19 20
python3 -B proof/B/color.py whole19 slice19 20
c++ -std=c++17 -O3 checks/overlaps.cpp -o overlaps
./overlaps
```

Expect identical packing families after expansion. All original CNFs, binary tools and proof traces remain local. Their sizes and digests appear in `replay.csv`. The following generates new proofs. Solver exits of 10 on the four 19 controls and 20 on both 20 cases are expected, so use an interactive shell without errexit. Check each model decoder exits 0 and each proof checker returns 0 and reports `s VERIFIED`.

```sh
tools/cadical -q --plain --forcephase --no-phase proof/A/tree-whole19.cnf > aw.log
python3 -B proof/model.py A tree-whole19 aw.log
tools/cadical -q --plain --forcephase --no-phase proof/A/tree-slice19.cnf > as.log
python3 -B proof/model.py A tree-slice19 as.log
tools/cadical -q --plain --forcephase --no-phase proof/B/whole19.cnf > bw.log
python3 -B proof/model.py B whole19 bw.log
tools/cadical -q --plain --forcephase --no-phase proof/B/slice19.cnf > bs.log
python3 -B proof/model.py B slice19 bs.log
tools/cadical -q proof/A/tree-20.cnf A.new.drat
tools/drat-trim proof/A/tree-20.cnf A.new.drat
tools/cadical -q proof/B/20.cnf B.new.drat
tools/drat-trim proof/B/20.cnf B.new.drat
```

For A the prefix chooses sixteen sevens up to symmetry. A tree selects a domain and the remaining four classes must satisfy line and support constraints. B uses all labelled prefixes, fixes a further pair and assigns the remaining squares two colours. Both systems test full-board controls and restricted controls at 19. See the [criterion review](panel/criterion.md) for the reduction, controls and limits of the DRAT checks.

The four panel decisions are frozen. Paths in them describe the local review layout. Raw web pages, third-party tables, local build products and scratch copies are omitted. Links to omitted snapshots in the panel files refer to the review archive. For the public originals, match their filenames in [the source receipts](panel/novelty-files/receipts.jsonl). The verification command above does not use these resources.
