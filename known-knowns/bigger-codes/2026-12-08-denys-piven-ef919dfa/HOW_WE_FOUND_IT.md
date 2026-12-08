# How we found it (contributor text, unverified)

The brief was to raise as many open cells of the table as possible. The ruin-and-recreate search behind pull
request #1364 (A(26,6,11) >= 12544) re-solved a region of a few thousand candidate words at a time and climbed
slowly. A new engine (`hunt.c`) instead runs the iterated local search of Andrade, Resende and Werneck over the
whole space of weight-w words at once, with one conflict counter per word and neighbours generated on the fly.
On A(26,6,11) it went from 12548 to 12668 in one minute on one core, where ruin and recreate had needed hours for
40 words.

One overnight run then gave every open cell of the table that fits in memory (282 of 386) a slice of 120-300
seconds, starting from the best code we had for it: the table's record code, or a larger code from a public pull
request. Slices went on to the cells that kept improving. 15 cells moved above the record that night; one of them
(A(30,10,15)) was overtaken by an update of the table published the same evening, so 14 packages remain, one per
cell. Most small cells (n <= 21 for d = 4) and all cells with d >= 12 did not move.

For this cell, the start code was our own 12548-word code (descended from the table's 12504-word code by Benjamin Meadows; an earlier 12544-word version is pull request #1364, to be closed in favour of this package) (12548 words), and the search raised it to 12723.
