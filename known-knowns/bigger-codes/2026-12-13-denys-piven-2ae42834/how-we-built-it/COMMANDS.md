# Commands

Machine: Apple M4 Pro laptop (14 cores, 24 GB), Apple clang, Python 3.12. Words are 64-bit integers, bit i =
coordinate i; two weight-5 words conflict (distance < 6) when they share more than t = 5 - 3 = 2 ones.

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

Seed of the object: our own A(32,6,5) code of 404 words, `seed-A-32-6-5-404words.txt` in this folder (hex words, bit i =
coordinate i). It was built by the same search on the cell A(32,6,5) (`logs/progress-32-6-5.log`); it is below the table's
416 for that cell, so it is no record, and it shares no word with the table's cyclic A(32,6,5) code
(https://aeb.win.tue.nl/codes/cwc/d6/i32.5). Shortened on coordinate 31, the coordinate with the fewest ones (47 of the 404
words have a one there), it gives 357 words of length 31: the words with a zero in coordinate 31, with that coordinate deleted.

Runs of 2026-12-10 to 2026-12-13 on A(31,6,5): `logs/progress-31-6-5.log` lists every slice on this cell (one line per slice).
Slices before 2026-12-13 reached at most the table's 372 and never went above it. The slice at 03:58 on 2026-12-13 (`seed short0`) started from the
357-word shortened code and reached 377 in 300 seconds; later slices gained nothing. Sizes 357 (seed) -> 377.

The object shares no word with the table's 372-word cyclic code (https://aeb.win.tue.nl/codes/cwc/d6/i31.5, 12 base words
as 0/1 rows, character i = coordinate i, under the cyclic shift of the 31 coordinates), and 294 of its 377 words with the
357-word shortened code it descends from.

## Reproducibility

The slices are seeded at random and `hunt3` stops on wall-clock time, so a replay takes a different path and will
not reproduce the object byte for byte. The claim rests on the object and the checker only.
