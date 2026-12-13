# How we found it (contributor text, unverified)

A local search (`hunt3.c`: 64-bit words, one conflict counter per word of the whole space, forced insertions from
buckets of words with few conflicts) runs quietly over the open cells of Brouwer's table, 4 processes at
background priority, 300 seconds per cell per slice, each slice from the best code held for the cell.

For this cell, slices from 2026-12-10 on reached at most the table's 372 and never went above it. Our scheduler (`smart_hunt.py`) also builds start
codes from neighbouring cells; here it took our own A(32,6,5) code (404 words, below the table's 416 for that cell) and shortened
it on its coordinate with the fewest ones. One slice of 300 seconds went from those 357 words to 377, above the table's 372.

The object does not descend from the table's 372-word cyclic code. Its seed is our own A(32,6,5) code of 404 words (how-we-built-it/seed-A-32-6-5-404words.txt, hex words, bit i = coordinate i), shortened on coordinate 31, the coordinate with the fewest ones (47): the 357 words with a zero in that coordinate, with the coordinate deleted. The slice with `seed short0` in the log (03:58 on 2026-12-13) went from that shortened code to 377 words, above the table's 372. 294 of the object's 377 words are words of the shortened code. The 404-word code came from the same search on A(32,6,5) (log lines for that cell are included); it is below the table's 416 for that cell and shares no word with the table's cyclic code there.
