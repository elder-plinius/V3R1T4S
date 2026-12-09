context: fresh-context AI reviewer within this run

# Criterion lens (CRITERION) — partial win `p1`

## p1 as quoted (claim/CLAIM.md)

> `p1`: A new exact or improved Gallai number listed as open in arXiv:2606.22155
> (for example a 4-colouring of a window of length 94 or more with no monochromatic
> homothet of {0,1,3}, beating G_4({0,1,3}) >= 94), verified by exhaustive homothet
> enumeration.

Two literal requirements: (a) the number is listed as **open** and is **improved**;
(b) the improvement is **verified by exhaustive homothet enumeration**. The parenthetical
shows a colouring of a window at least as long as the published bound, so a lower-bound
improvement of this shape is inside the intended reading, not a stretch.

## What I checked

**Extract self-consistency (`paper_extracts.txt`).** Table 3, three-colour rows, carry
`{0, 1, 7}` / `⩾87` / `open` on consecutive lines — a lower bound with the status column
reading `open`, not an exact `= 87`. The Table 3 caption says the last three rows are
"certified avoidance colorings (Appendix D); their refutations lie beyond the present
compute budget", and Remark 30 lists `G3({0, 1, 7}) ⩾87` among the gaps "(certified
colorings, no refutation yet)". Two independent passages in the same extract agree, so the
cell is open, not settled, and `⩾87` is not a mis-read `= 87`. `status_source.md` gives
URLs, retrieval times and three sha256 values; no source was re-fetched, as instructed.

**Appendix D witness, verified and used to calibrate.** I rebuilt the 86-character colouring
string from the extract's three wrapped digit lines (length 86) and compared it to
`appendix_d_017.txt`: exact match, character for character. Running the supplied checkers on
that 86-cell witness gives 486 homothets, 0 monochromatic, PASS — the triple count predicted
by `sum_{k=1..12} (86 - 7k) = 486`, matching my own independent third re-derivation. So the
checker reproduces the paper's own certified witness under the same convention that the
claim uses; the construct is calibrated, not assumed.

**Main object.** `colouring_97.txt` passes under three separate implementations — the supplied
Python checker (624 homothets, 0 monochromatic), the supplied C checker compiled and run
(624, 0, PASS), and my own re-enumeration over `(first term, k)` rather than `(k, base)`
(624, 0). All 97 positions present exactly once, colours all in {0,1,2}, all three colours
used. Calibration in the other direction: five random 97-colourings yield 352 monochromatic
triples, so 0 is not an artefact of a vacuous checker. The 97-colouring is also not the
paper's 86-cell witness with cells appended (first 86 colours differ), so it is an independent
construction rather than a relabelled citation.

**Off-by-one.** Definition 18 makes `G_r(S)` the least N such that every r-colouring of N
consecutive integers contains a monochromatic homothet. A 97-point colouring with none proves
`G_3 > 97`, hence `G_3 >= 98`. The convention is anchored by the paper's own usage: its
Appendix D row reads "`G3({0, 1, 7}) ⩾87`: no monochromatic homothet on **86** cells", i.e.
86 cells → `⩾87`. The claim's 97 → 98 is the same shift, not an invented one. `98 > 87`, so
the published bound is strictly beaten, by eleven.

**Subsumption.** `{0,1,7}` is its own row. The paper's reflection `S ↦ max(S) − S` sends it
to `{0,6,7}`, a different set, so it shares no value with another row; no other extracted row
is for the same set, and Remark 30 treats it as unresolved. Nothing in the evidence contains
a stronger statement for this cell that would swallow the result.

## Residual limits (do not change the verdict)

- The Table 3 cut is partial: the first extracted lines are the tail of a decided row (`77`,
  solver times) and the four-row appendix block includes `{0,1,5} ⩾70` while the caption speaks
  of the "last three rows". That is a tension inside the paper's own prose; it does not touch
  the `{0,1,7}` row, which is present, unambiguous, and corroborated by Remark 30.
- Because re-fetching is forbidden and the extract is a cut, I can only confirm that the cell
  is open and `⩾87` as presented; I cannot audit the full Table 3 or rule out a stronger
  statement elsewhere in the paper. Novelty beyond this cell is another panel role's lens.

## Verdict

The claim meets `p1` literally: one formerly open Table 3 cell, `G_3({0,1,7})`, improved from
`>= 87` to `>= 98`, by an independently checked 97-cell 3-colouring, exhausted over every
homothet rather than sampled. Genuine, non-subsumed, single-cell.

confirmed_scope: colouring_97.txt is an exhaustively verified 3-colouring of 97 consecutive integers with no monochromatic homothet of {0,1,7}, so G_3({0,1,7}) >= 98, which strictly beats the open Table 3 bound >= 87 of arXiv:2606.22155 — and nothing beyond that bound comparison is claimed here.

pass: true
