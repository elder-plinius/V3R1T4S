# How the object was built

contributor text, unverified

1. `cc -O2 -o enum_sound enum_sound.c`
2. `CAPLOG=cap.txt ./enum_sound 10 wrap 2000000`
   This generates every canonical wrapping program of length <= 10 (maximal runs, no adjacent inverse
   pair), executes each, and writes every program that hits the step cap to `cap.txt`.
3. `cc -O2 -o exact_t exact_t.c`
4. `./exact_t wrap 50000000 < cap.txt > decisions.txt`
   Exact cycle detection by memcmp on the full configuration; no hashing. All ten verdicts LOOP.
5. Witnesses were read from `./enum_sound 11 wrap 2000000`, which lists a shortest program per value at
   each length; each of the 22 was replayed with the reference checker.

The object `certificate.json` records the 22 cells, the ten cap hitters with verdicts and step counts,
the counters, and the page snapshot hash.
