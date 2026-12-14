# Criterion skeptic

context: fresh delegated skeptic session
checked_utc: 2026-12-09T10:41:48Z

The binding `constant-weight-codes` criterion in the pinned V3R1T4S
`bank/targets.json` requires an explicit code of 27-bit words of weight 9,
pairwise distance at least 6, whose size strictly exceeds the live Brouwer
lower bound and the cited paper values, without exceeding the upper bound.
The code's validity is assigned to the separate reproduction skeptic.

At 2026-12-09T10:41:06Z the [Brouwer table](https://aeb.win.tue.nl/codes/Andw.html)
returned HTTP 200 and printed A(27,6,9) as **8325–23673** (source `Pl`).
The fetched 132,066-byte HTML has SHA-256
`de1fe0c4a61df840f7c41df6d860253e4c6d3a2fefd785ebbdb7bf1f27382973`.
Thus 8,326 beats the printed lower bound and the repository's previously
published 8,325-word code by one, and is below the printed upper bound.
The table's displayed weights stop at 14 for n=27, so it has no separate
A(27,6,18) cell. Complementing every coordinate proves that the mirror
cell has exactly the same optimum and does not change the comparison.

The [Echols table](https://arxiv.org/html/2608.13906v1) does not list this
cell; [Lysenstøen](https://arxiv.org/html/2607.19550v1) addresses four
different cells; [Dzoba](https://arxiv.org/html/2610.24025v1) reports
8,112 for a restricted A(27,6,9) search; and
[Iskandar](https://arxiv.org/abs/2611.24958) lists thirteen other cells.
A web search for this exact cell found no later arXiv construction at 8,326
or above. This is a bounded literature check, not proof that no such work
exists. The separate novelty skeptic must make the final novelty assessment.

confirmed_scope: The attached 8,326-word code is an A(27,6,9) construction strictly above the live table's 8,325 lower bound and the checked paper values for this cell while below its 23,673 upper bound, conditional on independent code verification.
pass: true
