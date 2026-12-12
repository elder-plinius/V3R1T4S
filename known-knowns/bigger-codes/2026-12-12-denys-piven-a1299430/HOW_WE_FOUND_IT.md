# How we found it (contributor text, unverified)

A local search (`hunt3.c`: 64-bit words, one conflict counter per word of the whole space, forced insertions from
buckets of words with few conflicts) runs quietly over the open cells of Brouwer's table, 4 processes at
background priority, 300 seconds per cell per slice, each slice from the best code held for the cell.

For this cell the start code was the table's record code (label Car) (1366 words), and the search raised it to 1375. Most slices gain
nothing; the log lists every slice on this cell from that size on.

The object does not descend from the 1366-word start code. Its seed is the table's A(32,8,8) code (1713 words, label Lin: https://aeb.win.tue.nl/codes/cwc/d8/a32.8.8.1713H ) shortened on coordinate 27, the coordinate with the fewest ones: the 1325 words with a zero in that coordinate, with the coordinate deleted. The slice with `seed short0` in the log (02:07 on 2026-12-11) went from that shortened code to 1371 words, above the best code held (1366), and replaced it; the later gains (1374, 1375) came from slices that started from the best code held. 1075 of the object's 1375 words are words of the shortened code. Bit order: bit i of a hex word is coordinate i, in this package and in the table's files.
