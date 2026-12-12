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
- `smart_hunt.py` (start: `sh smart.sh start`) runs all open cells of the table that fit in memory: 4 `hunt3` processes at
  background priority, slices of 300 seconds, cells drawn at random with weights that grow with past gains. A slice
  starts from the best code held for the cell or from a code derived from a neighbouring cell (the code of
  A(n-1,d,w) with a zero coordinate appended, or a shortening of a code of length n+1).
  The schedulers read the cell list from a local copy of the table (a JSON file made by the tools at
  https://github.com/DenysPiven/constant-weight-codes), so they do not run from this folder alone.

## This cell

Start code of the object's line: 17513 words of length 41: our own A(40,4,5) code (V3R1T4S pull request #1433), https://raw.githubusercontent.com/DenysPiven/constant-weight-codes/main/codes/d4/a40.4.5.17513.txt ,
with coordinate 40 added and set to zero in every word (the hex words are unchanged). That code is not in the table; it grew from the
table's A(39,4,5) code (15618 words, label Ad) with a zero coordinate appended. The table hosts no code for A(41,4,5) itself (its
bound 19258 has label p).

Runs of 2026-12-10 to 2026-12-11: the log lists every slice on this cell by smart_hunt.py (25 slices, 7533 seconds). The first
lines (from 2026-12-10 20:51) belong to an earlier line of codes that started from the table's 17504-word A(40,4,5) code with a zero
coordinate appended and reached 19570 (V3R1T4S pull requests #1417 and #1434). The slice at 11:16 on 2026-12-11 (`seed ext0`)
started from the 17513-word code instead, reached 19571, above the best code held, and replaced it; every later gain started from
the best code held. So the object's own sizes are 17513 -> 19571 -> 19576 -> 19579 -> 19581 -> 19582 -> 19583.
Log: `logs/progress-41-4-5.log` (one line per slice).

The object shares 17030 of its 19583 words with the 17513-word start code (read with coordinate 40 zero), and 15258
with the table's A(39,4,5) code (15618 words, read with coordinates 39 and 40 zero).

## Reproducibility

The slices are seeded at random and `hunt3` stops on wall-clock time, so a replay takes a different path and will
not reproduce the object byte for byte. The claim rests on the object and the checker only.
