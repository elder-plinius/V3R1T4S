# Commands

Machine: Apple M4 Pro laptop (14 cores, 24 GB), Apple clang, Python 3.12. Words are 64-bit integers, bit i =
coordinate i; two weight-8 words conflict (distance < 8) when they share more than t = 8 - 4 = 4 ones.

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
- `smart_hunt.py` (start: `sh smart.sh start`) runs all open cells of the table that fit in memory: 4 `hunt3` processes at
  background priority, slices of 300 seconds, cells drawn at random with weights that grow with past gains. A slice
  starts from the best code held for the cell or from a code derived from a neighbouring cell (the code of
  A(n-1,d,w) with a zero coordinate appended, or a shortening of a code of length n+1).
  The schedulers read the cell list from a local copy of the table (a JSON file made by the tools at
  https://github.com/DenysPiven/constant-weight-codes), so they do not run from this folder alone.

## This cell

Seed of the object: the table's A(32,8,8) code (1713 words, label Lin, Qihong Lin): https://aeb.win.tue.nl/codes/cwc/d8/a32.8.8.1713H ,
shortened on coordinate 27 (the coordinate with the fewest ones): 1325 words of length 31. 1059 of the object's 1374 words
are words of this shortened code.

The search on this cell started from the table's A(31,8,8) code (1366 words, label Car): https://aeb.win.tue.nl/codes/cwc/d8/a31.8.8.1366H ;
that code is the bar this claim is measured against, and the object does not descend from it.

Run of 2026-12-10 to 2026-12-11 from that size on: 10 slices on A(31,8,8), 3092 seconds in total; sizes 1366 -> 1371 -> 1374.

The first gain on this cell (1366 -> 1371, the slice with `seed short0` in the log) did not start from the table's A(31,8,8) code but from a shortening of the table's A(32,8,8) code (1713 words, label Lin: https://aeb.win.tue.nl/codes/cwc/d8/a32.8.8.1713H ): the words with a zero in the coordinate with the fewest ones, with that coordinate deleted. The next gain (1371 -> 1374) started from that 1371-word code.
Log: `logs/progress-31-8-8.log` (one line per slice).

Bit order: here bit i of a hex word is coordinate i, as in all files of this package. With that order the object shares
no word with the 1366-word Car code; if the leading bit of each hex word is read as coordinate 0 instead, 447 words coincide.

## Reproducibility

The slices are seeded at random and `hunt3` stops on wall-clock time, so a replay takes a different path and will
not reproduce the object byte for byte. The claim rests on the object and the checker only.
