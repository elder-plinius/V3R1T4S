# Commands

Machine: Apple M4 Pro laptop (14 cores, 24 GB), Apple clang, Python 3.12. Words are 32-bit integers, bit i =
coordinate i; two weight-11 words conflict (distance < 6) when they share more than t = 11 - 3 = 8 ones.

Build:

    cc -O3 -march=native -o hunt hunt.c
    cc -O3 -march=native -o vfy vfy.c

- `hunt n d w code.txt out.txt seconds seed` is an iterated local search for a maximum independent set in the
  conflict graph of ALL weight-w words of length n. The graph is never stored: one conflict counter per word of
  the whole space (indexed by its combinatorial rank) and the neighbours of a word are generated on the fly
  (swap up to d/2-1 ones with zeros). Moves: free insertions, (1,2)-swaps (remove one code word, insert two),
  and forced insertion of a word with one or two conflicts found next to a random code word, with an undo log;
  a move is kept when the code does not shrink (rarely when it shrinks by one). Writes out.txt only when the
  code grew.
- `vfy n d w code.txt` checks a code by looking up every conflict neighbour of every word in a hash set (or all
  pairs for small codes). Every larger code was checked with it before it replaced the best one.
- `hunter.py` runs the whole table: 5-10 `hunt` processes in parallel, slices of 120-300 seconds per cell, each
  slice continues from the best code found so far for the cell. Start: `sh run.sh start`.

## This cell

Start code: 8734 words, DrZuzzjen (@DrZuzzjen), pull request #567 (open): https://github.com/elder-plinius/V3R1T4S/pull/567

Overnight run on 2026-12-08: 6 slices on A(25,6,11), 1506 seconds in total; sizes 8734 -> 8741 -> 8747 -> 8760 -> 8761.
Log: `logs/progress-25-6-11.log` (one line per slice).

The object shares 8065 of its 8761 words with the start code.

## Reproducibility

The slices are seeded, but `hunt` stops on wall-clock time, so a replay takes a different path and will not
reproduce the object byte for byte. The claim rests on the object and the checker only.
