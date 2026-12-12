# How we found it (contributor text, unverified)

The table has no code for A(38,6,5): its lower bound 714 carries label s (a shortened code). Our scheduler
(`smart_hunt.py`) also builds start codes from neighbouring cells. Here it took the table's 676-word code of A(37,6,5) (label Di),
appended a zero coordinate, and let the local search (`hunt3.c`) fill the new coordinate. One slice of 302 seconds went from 676 to
735 words, above the table's 714; a later slice raised it to 736 (sizes 676 -> 735 -> 736).
