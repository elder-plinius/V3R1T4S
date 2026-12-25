# How we found it

contributor text, unverified

1. We scored every public packing we could find for this cell and used the lowest value as the bar.
2. Random starts without symmetry, each finished by Newton's method, ran into the best public packing itself (0.2927726127) but not below it.
3. We then measured the symmetry of that public packing: a cyclic group of order 3 with one fixed line. That fact is all we took from it.
4. Random starts inside that symmetric family, relaxed and finished by Newton, reached 0.2927724918 in all five seeds, 263,825 starts in total, and
   nothing lower. The object is start 753 of seed 1. No published packing was used as a starting point.
5. Orders 2, 4, 5, 7 and 8 gave nothing better in short runs.
6. Control: 736 random kicks of the best public file never went below it. All 552 kicks up to size 0.2 fell back to that file.
