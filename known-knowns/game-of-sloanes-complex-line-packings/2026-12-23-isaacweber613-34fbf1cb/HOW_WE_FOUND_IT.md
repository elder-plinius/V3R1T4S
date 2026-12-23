# How we found it

contributor text, unverified

1. We scored every public packing we could find for this cell and used the lowest value as the bar.
2. Symmetric searches failed first: cyclic groups stopped at 0.2989084 and packings built from complex-conjugate pairs at 0.2988834.
3. Near a good packing all 136 overlaps are equal and ordinary descent crawls. We finished every start with Newton's method on the optimality
   conditions, which reaches an exact local minimum in a few hundredths of a second.
4. Three seeds with 92,214 independent random starts in total gave five different local minima below the best public file. The object is the lowest, start 5850 of
   seed 3. No published packing was used as a starting point.
5. Control: 880 random kicks of the best public file never went below it. With kicks up to size 0.2, 659 of 660 fell back to that file.
