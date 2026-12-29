# Birotary heptomino oddity — frozen 2026-12-29T03:14:17Z
id: polyomino-oddities-open-cells

Success means a polyomino P and a symmetry class S taken from one of Sicherman's single-polyomino oddity tables (Polyomino Oddities http://sicherman.net/oddities/index.html, Pentomino Oddities, Hexomino Oddities or Heptomino Oddities; not the one-sided, pair, composite, semi-oddity or polyking tables), plus an explicit figure F (set of grid cells) with symmetry S exactly as Sicherman defines it (e.g. lateral on cell = a mirror axis through cell centres) and an explicit tiling of F by k copies of P (reflections allowed), with k odd. One of three must hold on the live page: it shows '?' or 'Unsolved' for (P, S); the (P, S) cell of the pentomino table is blank (no known oddity; as of 2026-10-30 these are T and U for double diagonal, double rotary and full symmetry, and V for double lateral and full symmetry); or k is STRICTLY less than the listed minimal known count. Holeless-variant tables count separately and require F to be holeless. The pages must be re-fetched before claiming. Cells marked 'None' or 'Impossible' are excluded.

p2: For a '?' or 'Unsolved' cell, a SAT/DLX proof (with DRAT certificate) that no oddity with symmetry S exists using at most k tiles inside a bounding box of side L, for stated k >= 15 and L, labelled as a bounded result.

One single-polyomino cell on George Sicherman's main Heptomino Oddities page, Birotary / Unsolved, no holelessness requirement. No optimization or performance claim. One cell at a time in this prespecified screening order (narrow compact symbols first); an empty bounded screen or impracticable larger frontier moves to the next, not a global exclusion. At greater ranges use the same order among surviving cases. First complete, checked candidate ends exploration. If none, one rigorous p2 may be carried. The one-based ordinal is local shorthand only: match by exact shape in 7ounsz.png, sha256 4546bef67c66d4194969dcd5584e1edc8d53ed98080ac6e6d710e23abed510b9. Boxes use cell centres, odd-square ladder starting at 9 and increasing by two; unrestricted growth and other shapes of working region are allowed for finding a witness.

ordinal, top-left pixel x y, rows (# filled, left to right; y increases down)

3 79 1 #./#./##/.#/##
13 437 1 #./##/.#/.#/##
9 313 1 #./##/#./##/.#
15 499 1 #../##./.##/.#./.#.
4 106 1 #../#../##./.##/.#.
1 1 1 #../#../#../###/.#.
12 402 1 #../##./.#./###
19 647 1 #../###/#.#/..#
11 375 1 #./##/.#/##/#.
22 36 52 #../###/.#./.##
14 464 1 #../##./.#./.##/.#.
21 1 52 #../###/.#./.#./.#.
10 340 1 #../##./#../###
20 682 1 #../###/.#./##.
18 612 1 #../###/#.#/#..
5 141 1 #.../#.../##../.###
7 227 1 #.../#.../####/.#..
8 270 1 #.../#.../####/..#.
16 534 1 #.../##../.###/.#..
17 577 1 #../###/#../##.
23 71 52 #.../###./..#./..##
24 114 52 #.../####/.#.#
25 157 52 #.../####/..#./..#.
27 251 52 #..../#####/.#...
28 302 52 #..../#####/..#..
29 353 52 #..../#####/...#.
31 439 52 ##/#./#./#./##
32 466 52 ##./#../###/.#.
33 501 52 ##./#.#/###
34 536 52 .#./###/.#./.#./.#.
35 571 52 .#../####/.#../.#..
2 36 1 #.../#.../#.../####
6 184 1 #.../#.../####/#...
26 200 52 #..../#####/#....
30 404 52 #../#.#/###/.#.

All or nothing. Required: an explicit list of k tile cell sets, explicit F, centre, original mask. Strict parser verification/check.py (396e3ec275039c68d938acda910c998cec15605eb0b1fd656f0c29bb44c95d5e); require seven cells per tile congruent to mask by translations and D4, no overlap, k positive odd, union exactly F and edge-connected, occupied centre, invariance under the half turn and no extra symmetry (conservative). Independent implementation to check the same properties; fresh confirmation of table and public comparison, including picture. No minimality, uniqueness, performance or probabilistic statement. Exclude listed impossible, already known and composite/variant-only entries. Do not assume tile pairing. For p2 only: an entire L by L square with L at least 11, all locations and orientations and all odd k up to at least 15, independently justified encoding and checked DRAT ending in contradiction. Any partial is bounded only. No timeout, heuristic or subset stands in for a proof. Priority: the first ordinal in the queue with a nontrivial fully certified box if no witness. The empirical baseline rule is not involved.
null_test: not needed because only a deterministic explicit tiling checked against a live table or a complete deductive bounded certificate can qualify; no statistical, search-quality or beats-chance claim.

