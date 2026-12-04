context: Claude Code subagent, fresh context [Claude Sonnet 5.5]
# Reproduce report, mixed-z2-r11-g6-n450
[Edited 2026-11-28 at the maintainer's request on the pull request: the saved excerpt of the source paper was removed from the package, so the four places that named it now name the paper and its Table 1 instead. The checks, numbers and verdict are unchanged.]


Folder integrity: ran the hash list from inside the package folder (the paths in that list are relative to the package folder); every listed file reported OK. I then worked only on a private copy of the package. No network was used.

## Definition (quoted)
Claim: "object/mixed_z2_r11_g6_N450.json describes a [2,11;6]-mixed graph on 450 vertices (every vertex has 2 in-arcs, 2 out-arcs and 11 edges), with no cycle of length 2, 3, 4 or 5 when cycles follow edges in either direction and arcs only forward (the forward-arc cycle convention), which is below the upper bound 480 listed for [2,11;6] in Table 1 of arXiv:2506.20003."
Source paper definitions (arXiv:2506.20003, Preliminaries, quoted from the excerpt then saved in the package): "We represent walks, paths, and cycles as sequences of the form (v_0, v_1, ..., v_n), where each consecutive pair v_i and v_{i+1} is either edge- or arc-adjacent. The girth of the graph is defined as the length of its shortest cycle. ... A mixed graph is called regular if each vertex has exactly z incoming arcs, z outgoing arcs, and r undirected edges."
The quoted passage does not say outright whether an arc may be traversed against its direction. The cell's claim states the forward-arc convention (an edge in either direction, an arc only from tail to head).

## My checker (written before opening verify-it-yourself/)
- My own checker (written from scratch, not shipped in this package): loads the stored edge list and arc list only (it does not rebuild from generators), checks indices in range, no loops, no repeated edge or arc, each vertex has exactly r edges, z=2 in-arcs and 2 out-arcs, no vertex pair joined twice (edge plus arc, or two arcs), and computes the direction-blind girth (every edge and arc as one undirected link, BFS from every vertex).
- A second program in C (compiled with cc -O2; its input made by a small dump script; neither is shipped in this package): exhaustive depth-first search from every vertex over the forward digraph (each edge usable both ways, each arc only tail to head), counting every simple closed walk of length 2 to 6, excluding only the trivial use of the same edge back and forth. Counts for lengths 2..5 must be zero; length 6 must be positive.
Real output of these two programs:
== mixed-z2-r11-g6-n450
N 450 edges 2475 arcs 900
no loops True
edges distinct (no repeats) True
arcs distinct True
edge deg all r True in all z True out all z True
max adjacencies per vertex pair 1 pairs with >1: 0
direction-blind girth 4
forward-arc convention, simple cycles up to length 6:
len 2: 0 (closed cycles counted from each start vertex)
len 3: 0 (closed cycles counted from each start vertex)
len 4: 0 (closed cycles counted from each start vertex)
len 5: 0 (closed cycles counted from each start vertex)
len 6: 7236900 (closed cycles counted from each start vertex)
(The length-6 count is per start vertex, so each cycle is counted six times; all that matters is zero for 2..5 and positive for 6.)

## Both conventions
- Forward-arc convention (the one the claim states): no cycle of length 2, 3, 4 or 5; cycles of length 6 exist; so the girth is exactly 6. Reproduces.
- Direction-blind convention: girth 4, as printed above. So the claim reproduces ONLY under the forward-arc convention; I report that plainly.
- Which convention the source table uses, from checks on the saved data alone: if arcs were read as undirected links, this graph would have underlying degree 11 edges + 2 in-arcs + 2 out-arcs = 15 (it is a simple graph, no pair joined twice), and a graph of degree 15 with girth 6 needs at least the Moore bound 2(1 + 14 + 14^2) = 422 vertices. The saved Table 1 upper bound for this row is 480. That is not below the Moore bound, so this row alone does not separate the two readings (the rows [2,7;6], [2,8;6] and [1,2;6] do). Under the direction-blind reading the claimed order 450 is below the Moore bound 422 anyway, so a direction-blind girth of 6 is impossible for it, consistent with the girth 4 found.
  Row [1,2;6] (exact value 18 in Table 1 of the source paper): underlying degree 1+1+2 = 4, Moore bound for girth 6 is 26 > 18, so the table's exact value 18 is impossible under the direction-blind reading. Together these indicate that the source table counts forward-arc cycles. This is my own inference from the table, not a statement of the paper.

## Cell values
Order N = 450; saved upper bound for [2,11;6] = 480; N < 480: True. Parameters in the file: N = 450, edges, arcs counts above match N*r/2 edges and 2N arcs.

## Author's checker (run only after mine)
sha256 matches INDEX.csv (2c7b60282a1cf2cb4de947f8aa0554577cc57874f1d7c547ce6f1a90e05d8fb6)
checker verdict: PASS (valid under the forward-arc convention=True, N=450, table upper bound 480; direction-blind girth=4)
== negative control: one arc head changed must NOT be valid
negative control rejected as expected
ALL CHECKS PASS
It also reports stored lists equal to the graph rebuilt from the generators; agrees with my results (forward girth 6, direction-blind girth 4).

## Verdict
Regularity, simplicity, absence of forward-convention cycles of length 2..5 and presence of length 6 reproduce exactly by exhaustive search (not sampling). Under the direction-blind convention the girth is 4. The claim as written (forward-arc convention) reproduces; whether that convention is the table's is a criterion matter, with the Moore-bound inference above as supporting evidence.

pass: true
