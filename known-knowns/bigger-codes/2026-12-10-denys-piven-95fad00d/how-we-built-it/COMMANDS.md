# Commands

Machine: Apple M4 Pro laptop (14 cores, 24 GB), Apple clang, Python 3.12. Words are 64-bit integers, bit i =
coordinate i; two weight-5 words conflict (distance < 4) when they share more than t = 5 - 2 = 3 ones.

Build:

    cc -O3 -march=native -o hunt3 hunt3.c

- `hunt3 n d w code.txt out.txt seconds seed [profile]` is an iterated local search for a maximum independent set
  in the conflict graph of ALL weight-w words of length n (n <= 64, C(n,w) below 2^32). The graph is never stored:
  one conflict counter per word of the whole space (indexed by its combinatorial rank) and the neighbours of a
  word are generated on the fly (exchange up to d/2-1 ones for zeros). Every word outside the code with one to six
  conflicts sits in a bucket by its conflict count. Moves: free insertions, (1,2)-swaps (remove one code word,
  insert two), and forced insertion of a word from the cheapest non-empty bucket, with an undo log; a move is
  kept when the code does not shrink (rarely when it shrinks by one). Writes out.txt only when the code grew.
  Code files are hex words, one per line, bit i = coordinate i.
- `verify.py file n d w` checks a code over all pairs. Every larger code was checked with it before it replaced
  the best one for the cell.
- `long_hunt.py` runs the table's lists for longer codes (n > 32): 4 `hunt3` processes at background priority,
  slices of 300 seconds per cell, each slice continues from the best code found so far for the cell; the first
  slice starts from the table's record code, downloaded from the table's own link. Start: `sh long.sh start`.
  It reads the cell list from a local copy of the table (a JSON file made by the tools at
  https://github.com/DenysPiven/constant-weight-codes), so it does not run from this folder alone.

## This cell

Start code: 115322 words, the table's record code (label Di): https://aeb.win.tue.nl/codes/cwc/d4/a63.4.5.115322H

Run of 2026-12-10: 4 slices on A(63,4,5), 1372 seconds in total; sizes 115322 -> 115323 -> 115326 -> 115330 -> 115336.
Log: `logs/progress-63-4-5.log` (one line per slice).

The object shares 114353 of its 115336 words with the start code.

## Reproducibility

The slices are seeded at random and `hunt3` stops on wall-clock time, so a replay takes a different path and will
not reproduce the object byte for byte. The claim rests on the object and the checker only.
