# How we found it (contributor text, unverified)

A local search (`hunt3.c`: 64-bit words, one conflict counter per word of the whole space, forced insertions from
buckets of words with few conflicts) runs quietly over the open cells of Brouwer's table, 4 processes at
background priority, 300 seconds per cell per slice, each slice from the best code held for the cell.

For this cell the start code was the table's record code (label Piv) (75727 words), and the search raised it to 75729. Most slices gain
nothing; the log lists every slice on this cell from that size on.

The table's 75727-word code is our own earlier code (one word more than the code of V3R1T4S pull request #1410). It was grown from Kerem Dilker's 75700-word code, the table's code for this cell before 2026-12-10 (label Di).
