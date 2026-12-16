# Seventeen total dominating classes on the 11×11 queens graph

## What
The exact bytes of `board.txt` certify tdom(Q_11) ≥ 17, raising Lauri's published lower bound of 16 for this pair, and imply tdom(Q_11) = 17 only in conjunction with the published upper bound of 17; the consulted public sources gave no superseding result.

## Check it yourself
Run `sh verify-it-yourself/run_checks.sh` from the package root. The final line is `PASS` when the witness is accepted and both corrupted control boards are rejected. The checks use Python 3 and should take less than a second on an ordinary laptop.

## Compared to
[Table 1 of Lauri's 2026 corrigendum](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf), fetched 2026-12-06T12:36:07Z, lists 16–17 for the total-domatic number of the 11×11 queens graph. The improved lower bound is 17. This construction meets p1 for the one total-domination cell.

## Not claimed
No improved upper bound, other board size, ordinary or independent domatic number, or world priority claim. This is a timed, clean regeneration of a previously explored private construction, not a prospectively preregistered first discovery. The local search is not an exhaustive nonexistence proof.

## Credits
Contributor: srnicolas. Credit to [Juho Lauri's original article](https://doi.org/10.47443/dml.2025.112) and [corrigendum](https://doi.org/10.47443/dml.2026.195) for posing the finite interval and establishing the previous bounds. The V3R1T4S target defines the comparison criterion.
