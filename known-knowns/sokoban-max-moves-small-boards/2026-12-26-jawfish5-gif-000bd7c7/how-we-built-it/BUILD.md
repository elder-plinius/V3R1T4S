# How the board was built

`opt_sokoban.cpp` is the search program (C++17, standard library only, up to 2 threads). It is included so the search can be inspected and rerun; the claim itself is checked only by `verify-it-yourself/`.

```sh
g++ -O2 -std=c++17 how-we-built-it/opt_sokoban.cpp -o opt_sokoban -pthread
./opt_sokoban 1 30 SECONDS 2 101 SEED.sok
```

Arguments: number of boxes, number of spaces, time budget in seconds, threads, the value to beat, and an optional seed board. The search is randomized and seeded from the clock, so a rerun need not reproduce the same board; the saved board is the object. The exact seed files and commands of the original run were not recorded in the search folder, so they are not listed here.

No PREREG.md was saved with the search; the success rule is the bank entry's own criterion for this target.
