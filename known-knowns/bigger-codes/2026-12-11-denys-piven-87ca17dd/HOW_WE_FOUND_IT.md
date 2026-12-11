# How we found it (contributor text, unverified)

A local search (`hunt3.c`: 64-bit words, one conflict counter per word of the whole space, forced insertions from
buckets of words with few conflicts) runs quietly over the open cells of Brouwer's table, 4 processes at
background priority, 300 seconds per cell per slice, each slice from the best code held for the cell.

For this cell the start code was the table's record code (label Piv) (17504 words), and the search raised it to 17513. Most slices gain
nothing; the log lists every slice on this cell from that size on.

The first gain on this cell from 17504 on (17504 -> 17506, the slice with `seed ext0` in the log) did not start from the 17504-word code but from the table's A(39,4,5) code (15618 words, label Ad: https://aeb.win.tue.nl/codes/cwc/d4/a39.4.5.15618H ) with a zero coordinate appended. Every later gain started from the best code held, so the object descends from that slice.

The table's 17504-word code is our own earlier code (V3R1T4S pull request #1405). It was grown from Kerem Dilker's 17495-word code, the table's code for this cell before 2026-12-10 (label Di).

In short: the object descends from the table's A(39,4,5) code (15618 words, label Ad, Peter Adel) with a zero coordinate
appended, not from the 17504-word code. It shares 15348 of the 15618 words of that code and 11752 of the 17504 words of
the earlier start code.
