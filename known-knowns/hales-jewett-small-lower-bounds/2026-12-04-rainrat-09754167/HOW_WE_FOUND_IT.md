# How we found it

*contributor text, unverified*

The target was the Hales-Jewett/Gallai bank entry.  The two open simplex cells
(`(3,3)` n=22 and `(4,2)` n=14) resisted every method tried — direct CDCL, CP-SAT,
breakout and annealing local search, large-neighbourhood repair, and a complete
24-way cube split.  The symmetric `(3,3)` n=22 walk plateaus at exactly one
monochromatic corner over billions of iterations, which is evidence that the cell is
unsatisfiable rather than merely hard.

The bank's enumerated partial win `p1` was the opening: improve the four-colour
Gallai number `G_4({0,1,3})`.  It is a one-dimensional problem (a 4-colouring of
`{0,...,N-1}` avoiding monochromatic `{b, b+k, b+3k}`), so the same weighted
breakout walk runs on it unchanged.  The paper's Theorem 28(i) proves `>= 94` from a
93-point witness and Remark 30 says the `N=94,95` windows resisted the paper's own
portfolio and local search.

The walk found 95-, 96-, 97- and 98-point colourings quickly (seconds to a few
minutes per window), and 99 points resisted 16 runs of 300 s.  The 98-point
colouring is the claimed object.  It was verified by two independent exhaustive
checkers (Python and C), and the published 93-point witness was re-verified to
reproduce the baseline.  Three fresh-context skeptics then reproduced the object,
checked the literature and the status page, and judged the partial win literally.

What failed is as useful as what worked: the simplex results are a clean negative
with the covered search spaces recorded, and the N=99 resistance is the next lead
for an exact value.
