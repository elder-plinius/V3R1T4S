# Commands

## The start code

`orbit_rows.py` expands https://aeb.win.tue.nl/codes/cwc/d8/i28.11 (sha256 0cb72c84e49197be7e837c8ed884d0887c27090432d20cce14e910c20d4ec5a9; 199 bytes: the line `$EXEC orbit`, two generators in cycle notation, `..` and one representative word) into the 2688 words of the orbit of the representative under the group the two generators generate, one 0/1 row per word, sorted. The file numbers the coordinates from the right (the program's docstring says how; numbering from the left gives 5376 words that are not a code of distance 8). The rows have sha256 a7c7c28c919f3a56b5f850e6e51844c76bc96eca65d73b506b1ffc39b8a89540.

## The program

`maxcheck.cpp` (C++17, standard library only, with `cwlib.hpp`). Usage: `maxcheck n d w codefile outfile [--seed S] [--iters I] ...` (all options are listed in the source). Words of weight w are at distance at least d exactly when they share at most w - d/2 ones, so here two words conflict when they share 8 or more of their 11 ones. The program checks the input code, then:

1. lists every weight-11 word of length 28 that is at distance at least 8 from all code words (the free words). Because C(28,11) = 21,474,180 is above 10^6 it uses its tree mode: a depth-first walk over partial words, coordinate by coordinate, that abandons a partial word as soon as it shares 8 ones with a code word; the walk finished inside its node budget (`tree subsets nodes 7448729 status 0`), so the list is exact: 33348 free words.
2. builds the conflict graph on the free words (an edge between two free words that share 8 or more ones) and runs an iterated local search for a maximum independent set (`--iters`, default 200000 iterations; random generator std::mt19937_64 seeded with `--seed`, default 1): (1,2)-swaps (remove one solution word, insert two of its neighbours whose only solution neighbour it was) as the local search, forced insertion of an old non-solution word as the perturbation, and a return to the best solution when the walk falls below it, after D. V. Andrade, M. G. C. Resende and R. F. Werneck (J. Heuristics 18 (2012)).
3. adds the independent set it found (here 1150 words) to the code and writes the result, sorted, after a `#` header line with its command line and the final size.

The program reads no clock and uses no threads; the result depends only on the input, the arguments and the seed.

## The commands of the object

```sh
c++ -O2 -std=c++17 -o maxcheck how-we-built-it/maxcheck.cpp
curl -sS -o i28.11 https://aeb.win.tue.nl/codes/cwc/d8/i28.11
python3 how-we-built-it/orbit_rows.py i28.11 28 > start.txt
./maxcheck 28 8 11 start.txt out.txt --seed 1
```

`out.txt` is the object, byte for byte (its first line is `# maxcheck: ./maxcheck 28 8 11 start.txt out.txt --seed 1 | M=3838`). `sh how-we-built-it/rebuild.sh` runs these commands (with -mpopcnt added on x86-64, which changes only the speed) and compares. `logs/rebuild-run.log` is the output of one replay on Linux x86-64 (g++ 14.2, Python 3.13): 14.6 CPU seconds in all, downloading and compiling included.

`logs/original-run.log` is the program's output in the original run (same start code, seed 1). Its counts (7448729 tree nodes, 33348 free words, 1150 words added, 3838 in all) are those of the replay; its tree-walk line reads `tree nodes` where the program in this package prints `tree subsets nodes`. It records no run time.
