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

Start code: 12548 words, our own 12548-word code (descended from the table's 12504-word code by Benjamin Meadows; an earlier 12544-word version is pull request #1364, to be closed in favour of this package): https://github.com/DenysPiven/constant-weight-codes/blob/aa65193/codes/d6/a26.6.11.12548.txt

Overnight run on 2026-12-08: 4 slices on A(26,6,11), 904 seconds in total; sizes 12548 -> 12668 -> 12693 -> 12709 -> 12723.
Log: `logs/progress-26-6-11.log` (one line per slice). The 12548-word start code was first raised to 12668 in a 60-second test run of the engine on 2026-12-07 (not in the log; that code was checked by both checkers), and the overnight run continued from 12668. The object shares 9751 words with the table's 12504-word code.

The object shares 9594 of its 12723 words with the start code.

## Reproducibility

The slices are seeded, but `hunt` stops on wall-clock time, so a replay takes a different path and will not
reproduce the object byte for byte. The claim rests on the object and the checker only.
