# How we found it (contributor text, unverified)

The table has no code for A(41,4,5): its lower bound 19258 carries label p (a construction using partitions), so a
search that starts from the table's hosted codes skips this cell. A new scheduler (`smart_hunt.py`) also builds
start codes from neighbouring cells. Here it took the 17504-word code of A(40,4,5), appended a zero coordinate, and
let the local search (`hunt3.c`) fill the new coordinate: every added word has a one in it or repairs the rest.
One slice of 302 seconds went from 17504 to 19568 words, above the table's 19258; later slices from that
code raised it to 19570 (sizes 17504 -> 19568 -> 19569 -> 19570).
