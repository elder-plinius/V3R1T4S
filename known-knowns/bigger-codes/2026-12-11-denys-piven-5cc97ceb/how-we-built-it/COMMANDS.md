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

Start code: 47460 words, the table's record code (label Can): https://aeb.win.tue.nl/codes/cwc/d4/a51.4.5.47460H

Run of 2026-12-11 from that size on: 32 slices on A(51,4,5), 10154 seconds in total; sizes of the best code held 47460 -> 47729 -> 47771 -> 47781 -> 47784 -> 47785 -> 47786 -> 47791 -> 47794 -> 47797.

Seven slices on this cell started from a seed derived from a neighbouring cell (`seed ext0` in the log): the table's A(50,4,5) code (43960 words, label Di, Kerem Dilker: https://aeb.win.tue.nl/codes/cwc/d4/a50.4.5.43960H ) with a zero coordinate appended (coordinate 50 set to zero in every word; the hex words are unchanged). Two of them gave a new best code. The first (14:46 in the log) went from that seed to 47729, and later slices from the best code held reached 47786. The second (18:33) went from the same seed to 47791, above the best code held, and replaced it; the next gains (47794, 47797) came from slices that started from the best code held. So the object descends from the second ext0 slice: its own size chain is 43960 (seed) -> 47791 -> 47794 -> 47797, and 42216 of the seed's 43960 words are in the object. Bit order: bit i of a hex word is coordinate i, in this package and in the table's files.
Log: `logs/progress-51-4-5.log` (one line per slice).

The object shares 3564 of its 47797 words with the 47460-word start code, and 42216 of the 43960 words of the
zero-extended A(50,4,5) code it descends from.

## Reproducibility

The slices are seeded at random and `hunt3` stops on wall-clock time, so a replay takes a different path and will
not reproduce the object byte for byte. The claim rests on the object and the checker only.
