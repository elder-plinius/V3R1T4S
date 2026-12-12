# How we found it (contributor text, unverified)

A local search (`hunt3.c`: 64-bit words, one conflict counter per word of the whole space, forced insertions from
buckets of words with few conflicts) runs quietly over the open cells of Brouwer's table, 4 processes at
background priority, 300 seconds per cell per slice, each slice from the best code held for the cell.

The search on this cell started from the table's record code (label Can, 47460 words), but the object does not descend from
that code: it descends from the zero-extended A(50,4,5) seed described below. Most slices gain nothing; the log lists every
slice on this cell from 47460 on.

Seven slices on this cell started from a seed derived from a neighbouring cell (`seed ext0` in the log): the table's A(50,4,5) code (43960 words, label Di, Kerem Dilker: https://aeb.win.tue.nl/codes/cwc/d4/a50.4.5.43960H ) with a zero coordinate appended (coordinate 50 set to zero in every word; the hex words are unchanged). Two of them gave a new best code. The first (14:46 in the log) went from that seed to 47729, and later slices from the best code held reached 47786. The second (18:33) went from the same seed to 47791, above the best code held, and replaced it; the next gains (47794, 47797) came from slices that started from the best code held. So the object descends from the second ext0 slice: its own size chain is 43960 (seed) -> 47791 -> 47794 -> 47797, and 42216 of the seed's 43960 words are in the object. Bit order: bit i of a hex word is coordinate i, in this package and in the table's files.

In short: the object descends from the table's A(50,4,5) code (43960 words, label Di, Kerem Dilker) with a zero coordinate
appended, not from the 47460-word code of the cell. It shares 42216 of the 43960 words of that code and 3564 of the 47460 words
of the cell's code. The full log lists every slice on this cell, including those whose line the object does not descend from.
