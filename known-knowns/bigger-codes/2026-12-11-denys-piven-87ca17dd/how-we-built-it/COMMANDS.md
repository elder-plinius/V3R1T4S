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
- `verify.py file n d w` checks a code over all pairs. Every larger code was checked before it replaced the best
  one for the cell.
- `long_hunt.py` (start: `sh long.sh start`) runs the table's lists for longer codes: 4 `hunt3` processes at background
  priority, slices of 300 seconds per cell in turn, each slice from the best code held for the cell.
- `smart_hunt.py` (start: `sh smart.sh start`) runs all open cells of the table that fit in memory: 4 `hunt3` processes at
  background priority, slices of 300 seconds, cells drawn at random with weights that grow with past gains. A slice
  starts from the best code held for the cell or from a code derived from a neighbouring cell (the code of
  A(n-1,d,w) with a zero coordinate appended, or a shortening of a code of length n+1).
  The schedulers read the cell list from a local copy of the table (a JSON file made by the tools at
  https://github.com/DenysPiven/constant-weight-codes), so they do not run from this folder alone.

## This cell

Start code: 17504 words, the table's record code (label Piv): https://aeb.win.tue.nl/codes/cwc/d4/a40.4.5.17504H

Run of 2026-12-10 to 2026-12-11 from that size on: 23 slices on A(40,4,5), 6927 seconds in total; sizes 17504 -> 17506 -> 17508 -> 17511 -> 17512 -> 17513.

The first gain on this cell from 17504 on (17504 -> 17506, the slice with `seed ext0` in the log) did not start from the 17504-word code but from the table's A(39,4,5) code (15618 words, label Ad: https://aeb.win.tue.nl/codes/cwc/d4/a39.4.5.15618H ) with a zero coordinate appended. Every later gain started from the best code held, so the object descends from that slice.
Log: `logs/progress-40-4-5.log` (one line per slice).

The object shares 11752 of its 17513 words with the 17504-word start code, and 15348 of the 15618 words of the
zero-extended A(39,4,5) code it descends from.

The table's 17504-word code is our own earlier code (V3R1T4S pull request #1405). It was grown from Kerem Dilker's 17495-word code, the table's code for this cell before 2026-12-10 (label Di).

## Reproducibility

The slices are seeded at random and `hunt3` stops on wall-clock time, so a replay takes a different path and will
not reproduce the object byte for byte. The claim rests on the object and the checker only.
