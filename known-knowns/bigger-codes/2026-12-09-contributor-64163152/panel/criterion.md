context: fresh delegated skeptic session

`claim/code.txt` contains 12,724 distinct 26-bit words of weight 11. An independent exhaustive check found no repeated 9-subset of occupied coordinates, so every pair has Hamming distance at least 6. Complementing all 26 coordinates gives the same size and distance at weight 15; the table displays only weights through 14 for this row, so there is no separate mirror entry to beat.

The live [Brouwer table](https://aeb.win.tue.nl/codes/Andw.html) lists 12,504–42,017 for A(26,6,11). Thus 12,724 strictly exceeds the lower bound by 220 and remains below the tabulated upper bound. The listed values in [Echols](https://arxiv.org/html/2608.13906v1), [Lysenstøen](https://arxiv.org/abs/2607.19550), [Dzoba](https://arxiv.org/abs/2610.24025), and [Iskandar](https://arxiv.org/abs/2611.24958) do not cover this cell. The cited earlier draft has 12,723 words, below this claim. The evidence establishes a strict lower-bound improvement, without claiming optimality.

confirmed_scope: The attached 12,724-word code is a valid A(26,6,11) construction strictly above the live table's 12,504 lower bound and the checked paper values for this cell while below its 42,017 upper bound.
pass: true
