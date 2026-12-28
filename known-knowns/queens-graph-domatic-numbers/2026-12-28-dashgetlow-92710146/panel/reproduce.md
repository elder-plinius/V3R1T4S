# REPRODUCE · ordinary domatic number of the 13 × 13 queens graph
context: fresh subagent

I confirm the joint result dom(Q₁₃) = 22. This is an offline mathematical and computational review. It does not establish publication priority.

## Definition and lower bound

I used the definition in `claim/CLAIM.md`, “The domatic number dom(Q_n) is the largest k such that the squares of the n x n chessboard split into k disjoint sets, each dominating the queens graph (every square holds a queen of the set or is attacked by one).” I wrote `panel/reproduce-files/own.cpp` and `own.py` before opening any author code. For integers 0 through 168, quotient and remainder on division by 13 give row and column. Equal row, equal column or equal absolute differences includes self. Independently, tracing all eight queen directions from every square and including the origin produces closed neighborhoods.

The 13 rows of 13 labels in `claim/board.txt` give each cell exactly one assignment, use every label 0 through 21, and satisfy all 3,718 closed-neighborhood demands. There are eight sevens, thirteen eights and one nine. The 21-class baseline passes all 3,549 demands. No independence or attack by a distinct teammate is required.

## Complete enumeration and upper bound

My search selects the least square in the union of the dihedral orbits of the members, then orients a member onto that square. Every cover can be oriented this way since the eight transformations preserve queen lines. The other members have orbit minima at least this large. All 28 possible anchors were tried and ties were allowed. For the first uncovered square, every completion contains a remaining queen that hits it. Branch on the first such queen in increasing order, excluding it and earlier candidates from later choices in that branch. This preserves all possible completions. At depth six test every possible final hit against the entire residual board. Any earlier complete cover would have stopped the run with a failure. The empty set covers nothing. Restoring all eight images and deduplicating gave 288 labelled sevens, no smaller covers, after 57,364,346 depth-six nodes. The sorted result equals both saved binary files byte for byte. I checked every record for size, distinct squares, range, domination and failure after every single deletion.

I also reran both supplied exhaustive searches. Pivot chooses a smallest remaining neighborhood, which is valid by the same first-hit argument. Suffix tried all C(167,5) = 1,018,963,693 increasing prefixes with room for two more squares. At least one remaining queen must hit the first hole. Take the lesser such hitter, permitting the other queen to be smaller only if it misses that hole. Intersecting the remaining candidates with every still-uncovered neighborhood gives exactly the valid pairs. A smaller cover could be extended to seven and would yield a deletable member, of which none occurred. Both runs matched my full result. The 41 archived representatives also expand to this list, with 31 orbits of size eight and ten of size four.

The marks {0, 1, 12, 16, 22, 25, 40, 84, 118, 143, 156, 167, 168} hit all 288 sets. Exactly 168, 100 and 20 sets hit one, two and three marks respectively. Disjoint sevens therefore use distinct marks, so their count s is at most 13. A k-partition has 169 ≥ 7s + 8(k − s) = 8k − s. Thus 23 needs at least 15 sevens and every k ≥ 23 is impossible. Separately, I computed a maximum of 11 disjoint sevens by exhaustive clique search on disjointness. Greedy proper coloring bounds each candidate prefix because a clique uses at most one vertex of each color. Reverse branching deletes each considered vertex and recurses on its neighbors in the prefix. The 11-set witness is in `own.log`. The 13 marks alone suffice for the upper bound.

## Independent formula and proof checks

After reviewing the author encodings I wrote `regen.py` using my own census, neighborhoods and a separate incidence-based reconstruction. All four formulas matched byte for byte, as did the author replays.

| Formula | Variables | Clauses | CaDiCaL |
|---|---:|---:|---|
| A22 | 4,097 | 81,118 | SAT |
| A23 | 4,370 | 86,949 | UNSAT |
| B22 | 7,610 | 66,058 | SAT |
| B23 | 8,168 | 72,206 | UNSAT |

A imposes exactly one label per square by a positive clause and pairwise exclusions, then directly requires every label in each closed neighborhood. A team flag implies monochromaticity via the first member. Teams are grouped by least mark. Each of 8k − 169 levels requires some occupied bucket and every chosen bucket above the first level requires a strictly lower index on the preceding level. Tracing backward forces that many distinct buckets even without level uniqueness. Conversely, a partition supplies enough actual seven-classes with distinct least marks. Set their flags and select one such bucket per level in increasing order. Flags need not force exact class size, as soundness of the decoded partition follows already from the board clauses.

B uses five bits, excludes out-of-range codes, and makes each equality flag equivalent to a valid code. Each color has witnesses on the 76 rows, columns and diagonals. A witness needs a member on its line and each square needs one of its four lines witnessed. I checked the union of those lines equals the closed neighborhood at every square. Adjacent equalities along each flagged team force monochromaticity, and all 13,508 overlapping pairs are excluded. The 13 greedy groups each have a common square. The counter merge expresses that child counts at most i,j bound the sum by i+j and counts at least i,j force at least i+j, up to the quota. Inductively each threshold is exact. For a false threshold take the actual child counts below it, or increase their sum to one below the threshold. For a true threshold distribute that many units across the child counts. Truncation cannot lose thresholds through the quota. Each group permits at most one flag and the root requires the quota. Actual seven-classes extend any partition by assigning their flags and exact counters. For both encodings the board-dependent polarity changes at 22 are bijective variable complements, with no fixed board units.

I checked all literals of the complete saved and fresh SAT assignments against every clause, decoded both versions of both models, and verified that each equals the 22-board. The supplied CaDiCaL returned 10 for both controls and 20 for both upper formulas. Fresh solver outputs and DRAT files matched their saved counterparts byte for byte. The supplied drat-trim returned success and VERIFIED on both saved and both fresh proofs. Its backward checks report ignored pseudo-unit deletions. Each input itself conflicts by unit propagation, which I independently confirmed after 106 and 203 propagated literals respectively. The warnings do not affect either contradiction.

## Replay record

All 69 entries in `claim/evidence.sha256` checked. The optional construction reproduced the roots, the restricted pool and the board byte for byte. I also checked all 74 roots and all 5,164 restricted eight-sets directly. A repeat formula and solver run with a different Python hash seed agreed. B's line-number ordering uses a set of integer tuples and may vary across interpreter implementations. The local Python 3.9.6 replays matched.

Files are in `panel/reproduce-files/`. From that directory, the independent run uses `clang++ -std=c++17 -O3 own.cpp -o own`, `./own`, `python3 -B own.py`, `python3 -B regen.py` and `python3 -B extras.py`. See `own.log`, `hashes.log`, `regen.log`, `regen-repeat.log`, `extras.log`, `savedA.out`, `freshA.out`, `savedB.out` and `freshB.out`. The supplied-program replay is recorded in `replay.sh` and `replay.log` and needs a fresh replay directory because the construction creates its board exclusively.

pass: true
