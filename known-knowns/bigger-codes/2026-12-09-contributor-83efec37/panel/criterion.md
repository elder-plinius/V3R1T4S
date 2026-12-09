context: fresh delegated skeptic session

`claim/code.txt` contains 1,932 distinct 24-bit words of weight 5. An independent exhaustive check found no repeated 4-subset of occupied coordinates, so every pair has Hamming distance at least 4. Complementing all 24 coordinates gives the same size and distance at weight 19; the table displays only weights through 15 for this row, so there is no separate mirror entry to beat.

The live [Brouwer table](https://aeb.win.tue.nl/codes/Andw.html) lists 1,926 for A(24,4,5), giving a strict gain of 6. Its distance-4 section specifies lower bounds only, so it supplies no tabulated upper bound for this cell; the elementary 4-subset packing bound is 2,125, above 1,932. The listed values in [Echols](https://arxiv.org/html/2608.13906v1), [Lysenstøen](https://arxiv.org/abs/2607.19550), [Dzoba](https://arxiv.org/abs/2610.24025), and [Iskandar](https://arxiv.org/abs/2611.24958) do not cover this cell. The cited earlier draft has 1,930 words, below this claim. The evidence establishes a strict lower-bound improvement, without claiming optimality.

confirmed_scope: The attached 1,932-word code is a valid A(24,4,5) construction strictly above the live table's 1,926 lower bound and the checked paper values for this cell.
pass: true
