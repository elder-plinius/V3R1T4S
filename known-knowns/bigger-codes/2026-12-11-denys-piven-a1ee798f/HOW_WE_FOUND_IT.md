# How we found it (contributor text, unverified)

A local search (`hunt3.c`: 64-bit words, one conflict counter per word of the whole space, forced insertions from
buckets of words with few conflicts) runs quietly over the open cells of Brouwer's table, 4 processes at
background priority, 300 seconds per cell per slice, each slice from the best code held for the cell.

For this cell the start code was the table's record code (label Car) (1366 words), and the search raised it to 1374. Most slices gain
nothing; the log lists every slice on this cell from that size on.

The first gain on this cell (1366 -> 1371, the slice with `seed short0` in the log) did not start from the table's A(31,8,8) code but from a shortening of the table's A(32,8,8) code (1713 words, label Lin: https://aeb.win.tue.nl/codes/cwc/d8/a32.8.8.1713H ): the words with a zero in the coordinate with the fewest ones, with that coordinate deleted. The next gain (1371 -> 1374) started from that 1371-word code.
