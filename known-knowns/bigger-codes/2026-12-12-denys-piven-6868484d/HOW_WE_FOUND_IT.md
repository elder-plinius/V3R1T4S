# How we found it (contributor text, unverified)

The table has no code for A(41,4,5): its lower bound 19258 carries label p (a construction using partitions). Our scheduler
(`smart_hunt.py`) also builds start codes from neighbouring cells. Here it took our best A(40,4,5) code at the time (17513 words,
V3R1T4S pull request #1433), appended a zero coordinate, and let the local search (`hunt3.c`) fill the new coordinate. One slice of
303 seconds went from 17513 to 19571 words, above our earlier 19570-word code for this cell; later slices from that code raised it
to 19583 (sizes 17513 -> 19571 -> 19576 -> 19579 -> 19581 -> 19582 -> 19583).
