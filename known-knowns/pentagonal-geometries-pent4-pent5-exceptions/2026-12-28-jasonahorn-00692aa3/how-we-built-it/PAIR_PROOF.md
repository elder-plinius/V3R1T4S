# A difference-table check of the construction

This is a second way to inspect the same incidence file. It needs only the 43 non-comment rows of `bases.txt`. In particular, the search need not be trusted or rerun.

## Reading the rows

Write a core point as 3i+u, with 0 ≤ i ≤ 10 and u modulo 3. A shift adds one to u, staying in the same fibre i. Use the first 11 rows as N(3i), in order. Put each row and its next two shifts into the line list; these are N(3i+u), in order. The sets N are symmetric as a relation: if 3j+d occurs in row i, then 3i−d (reduce the second coordinate modulo 3 within fibre i) occurs in row j. No row uses its own fibre. For example 7 is in N(0) and 2 is in N(6).

Add the lines B = {37,38,39,40} and A = {33,34,35,36}, in that order. Each remaining line is a triple of core points with one outside point h appended. The triples for a given h form one class:

- For h = 33 and 34, develop each of the five rows in the corresponding section by all distinct shifts, including shift zero. Two rows in each section are whole fibres and have just one distinct shift.
- For h = 35 and 38, the 11 listed rows are the whole class. Shift the class once for h+1 and twice for h+2. We need no symmetry of A or B.

Check that each of the four starting classes partitions the 33 core points; the rest are shifts. Hence every core–outside pair occurs once. Pairs within each side occur once, and pairs joining A to B never occur.

## Checking core pairs by hand

For fibres i < j record a pair (3i+u, 3j+v) in position d = v−u modulo 3 of entry (i,j). A diagonal entry has only one position, for all pairs within the fibre. Each position represents three pairs related by shifts. Mark the table as follows:

- E: the four edges from 3i to N(3i), taking only those to higher fibres so the reverse does not count twice. These are intended to **remain absent**.
- N: the six internal pairs in each of the 11 neighbourhood seeds.
- T: the three internal pairs of every triple seed, except that a whole-fibre triple already contains its full orbit of three pairs, so it contributes just one diagonal mark.

Every position takes exactly one mark. For instance the second character of the (0,2) entry is E, for {0,7} and its shifts. Here is the table; read each off-diagonal word left to right as d = 0,1,2.

    i/j   0   1   2   3   4   5   6   7   8   9  10
      0   T TNN NET TTN ENN TNT TTE TNT TNN NTE NTT
      1       T ETT ETT NNT NTN ENT TNT NET TTN NNT
      2           T NTN ETN ETT NNT TNT TNN NNT TNT
      3               T TET NTN NTN TEN TNT TNN ETN
      4                   T NTT TTN NTN TTN ETN TTN
      5                       T NTN NET TTE NTN TEN
      6                           T NTT ENT NNT TET
      7                               T NNT TET NEN
      8                                   T TET TNN
      9                                       T NTT
     10                                           T

The 22 E, 66 N and 88 T slots account for all 528 core pairs. Distinct slots cannot give the same pair. The development uses each pair in each N or T slot once, including the special whole-fibre case. Thus the missing pairs at each core point x are exactly those to N(x), a line by construction. At each outside point they are precisely the four points on the other side, also a line. There are 123 lines, each with four distinct points. Each point has 36 collinear partners grouped without repetition in threes, so lies on 12 lines. This proves the required property without an injectivity condition on the opposite map.

`orbits.py` reproduces the table, rejects duplicate and missing marks, checks all eight partitions and compares the expanded list byte-for-byte with the given file. The two definition checkers take only the incidence file as mathematical input.
