# How we found it

Contributor text, unverified (the saved object is checked independently by `verify-it-yourself/` and the evening panel).

We selected the `knight-covering-large-boards` bank target because its Contest Center records are
hand/partial-search coverings from 2000-2004 and the domination check is exact and cheap. We first
parsed all 14 public board pages and reproduced every stated covering count with our own checker.
A CP-SAT feasibility sweep at one knight below each record for boards 22x22 through 30x30 was
capped at 30-60 seconds per board and remained UNKNOWN, producing no improved covering.

The search that worked ran a fixed-size swap simulated annealing search on the 35x35 board:
start from the published 182-knight pattern (credit Frank Rubin, Contest Center), remove one knight,
then iteratively swap selected and unselected squares with moves targeted at uncovered squares.
On seed 1, after 10.80 seconds and 9,434,418 iterations, it found a set of 181 knights with zero
uncovered squares. A standalone exhaustive Python checker and an independent awk checker confirm
181 distinct in-range coordinates cover all 1225 squares. The three-skeptic panel reproduced the
object, checked the live Contest Center and OEIS sources, and applied the criterion literally.
