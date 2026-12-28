# Ordinary domination on the 13 × 13 queens graph

**PROVED-HERE.** The maximum number of dominating classes in a partition is 22.

A square sees itself and every square in its row, column or either diagonal. Occupancy never blocks an edge in this graph. A dominating team sees every square. Number cells 0 through 168 in row-major order, starting at the top left.

## Attainment

The [grid](object/board.txt) assigns a single label to every cell. For each label collect its row indices, column indices, row-plus-column sums and row-minus-column differences. For every cell at least one of its four values occurs in the corresponding collection. This gives 169 × 22 successful checks. Eight teams use seven cells each, thirteen use eight, and one uses nine, accounting for all 169 cells. Attacking teammates are permitted.

## Exclusion

Let M consist of these 13 cells.

    0  1  12  16  22  25  40  84  118  143  156  167  168

The exhaustive check below finds no dominating team of size below seven. Among all 288 dominating sevens, 168 meet M once, 100 twice and 20 three times. Therefore every dominating team T satisfies

    |T| + |T ∩ M| ≥ 8.

For a partition into k teams each board cell contributes once and each marked cell contributes one more. Consequently 8k ≤ 169 + 13 = 182. This forces k ≤ 22. Equivalently 23 teams need at least 15 sevens sharing only 13 marks, which is impossible for disjoint teams. The argument permits arbitrary attack patterns and team sizes.

## Why the enumeration is complete

The [standalone verifier](verify-it-yourself/majority.cpp) uses neither a preloaded catalogue nor the marks during generation. It maintains uncovered cells and positions still available. For a chosen uncovered cell, at least one queen of any completion sees it. When two queens remain and there are at least three uncovered cells, choose any three. Some remaining queen sees at least two of these. The union of the three pairwise intersections of their neighborhoods is then a valid branch set. With one queen left, take the intersection of all outstanding neighborhoods.

Branch on the first member of this candidate set in a completion, excluding that position and earlier alternatives from subsequent steps. This preserves a path for every minimal solution. No cell is discarded simply because a placed queen attacks it. Search stops upon domination. A smaller solution would contain a smaller minimal one, so absence through six implies that all sevens are minimal. Both sides of the coverage matrix use the same permutation of the squares. Output is converted back to row-major order.

The two original enumerators provide separate checks. The pivot method branches on a least-choice hole. The sorted-prefix method tries all C(167,5) = 1,018,963,693 possible five-cell prefixes. Of the last two queens, choose the least one hitting the first remaining hole. Its partner may have smaller index if it misses that hole. The suffix program excludes only the competing hits up to and including the chosen queen, then intersects all remaining demands. An already dominating prefix would trigger a failure. Deleting any queen from any returned seven destroys coverage. A smaller solution could be padded to a seven with a deletable member. The sorted lists agree exactly.

## SAT certificates and their geometric premise

Each formula encodes a partition and adds necessary counting constraints. For k teams, at least 8k − 169 must be sevens. Every actual seven is in the exhaustive list above. Thus any partition admits the following choices of auxiliary variables.

* **A.** Give each square exactly one label and require every closed neighborhood to contain every label. Select the required number of actual seven-member teams, each monochromatic. Assign each its least mark. Their marks are distinct by disjointness. List the selected marks in increasing order, one per slot. This satisfies the bucket and predecessor conditions, which impose no order on the geometric partition.
* **B.** Use five bits per square, excluding unused codes. Activate a line witness for each label present on a line. The four lines through any cell include all labels, as required. Select actual sevens. Intersecting supports cannot both be selected. Grouping the supports by common cell gives groups of capacity one. At each binary merge set threshold j to true exactly when at least j leaves are selected below it. Counts add and can be truncated at the required threshold. These assignments satisfy the totalizer and the root condition.

Conversely the geometric clauses in either formula ensure a genuine partition. At 22, complementing selected variables according to the board changes variable names and signs reversibly. The controls verify every clause and decode to the grid. At 23 neither generator reads the grid. Both strengthened formulas are contradictory by unit propagation alone. DRAT-trim ignores a pseudo-unit deletion in backward mode and verifies both traces. The traces certify the formulas. Their applicability to all partitions rests on the separate completeness and extension arguments above.

**KNOWN.** The individual seven-member teams already appear up to symmetry in the [Bozóki et al. appendix](https://www.combinatorics.org/files/v26i4p45/13x13_7Q.html). The counting method has precedent in [Stackruns](https://stackruns.com/blog/2026-10-12-coherent-the-domatic-number-of-the-queens-graph/). The contribution considered here is attainment and the resulting equality.
