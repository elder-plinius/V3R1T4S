# Criterion check — `p1` (improved Gallai number listed as open), 3-colour {0,2,7}

context: fresh-context AI reviewer within this run

## Scope decided literally

`p1`: "A new exact or improved Gallai number listed as open in arXiv:2606.22155 (for
example a 4-colouring of a window of length 94 or more with no monochromatic homothet
of {0,1,3}, beating G_4({0,1,3}) >= 94), verified by exhaustive homothet enumeration."

Three conjuncts, all required: (a) the number is listed as **open** in the cited paper;
(b) the new value **improves** it (strictly); (c) verification is **exhaustive**
enumeration, not sampling. The `{0,1,3}` clause is an "for example", not an extra
requirement — it cannot be read as demanding four colours.

## What I checked (from saved bytes only, no re-fetch)

1. **Extract supports value and open status.** In `paper_extracts.txt`: Table 3 row
   `{0, 2, 7}` / `⩾87` / `open`; caption "The last three rows are certified avoidance
   colorings (Appendix D); their refutations lie beyond the present compute budget";
   Remark 30 "G3({0,2,7}) ⩾87 (certified colorings, no refutation yet)". Three
   independent places, mutually consistent, and the value is `⩾87`, not `= 87`.
   Cross-check on extract fidelity: the same fragment gives `{0,1,6} ⩾82` and
   `{0,1,7} ⩾87`, which Remark 30 repeats exactly; the caption's hyphenated wrap
   ("refu-/tation") survives, consistent with real line-wrapped sed output.
2. **Baseline and off-by-one.** Appendix D witness for `{0,2,7}` is exactly **86
   characters** (41 + 41 + 4), alphabet `{0,1,2}`, positions 0..85 once each. My own
   brute force over it: 486 triples `{c,c+2k,c+7k}`, k>=1, c+7k<=85, **0
   monochromatic** — so the paper's `⩾87` is internally consistent with its own
   witness. Same convention holds for `{0,1,5}` (69/69 cells -> ⩾70), `{0,1,6}`
   (81 -> ⩾82), `{0,1,7}` (86 -> ⩾87): N cells -> G >= N+1 throughout, so 100 cells
   -> G >= 101 is the correct label, not 100.
3. **Exhaustiveness and quantifiers.** Homothets restricted to k>=1 and fully inside
   the window (`c + 7k <= N-1`), matching Definition 18's "lying inside them"; no
   negative k, no k=0 degeneracy slipping in, no sampling. Independent re-run of both
   shipped checkers reproduces 665 triples / 0 monochromatic / PASS; my own
   from-scratch enumeration also gives 665 / 0 over positions 0..99.
4. **File format vs. code.** All 100 lines have 5 fields; field 1 is the position,
   field 5 is the colour (distribution 35/32/33 over 0/1/2); positions 0..99 once
   each, no duplicates. Both checkers read `p[0]` / `v[0]` as position and `p[-1]` /
   `v[k-1]` as colour, exactly as documented — the middle `0 0 0` padding is inert. A
   reader taking field 2 would see all-zero (monochromatic) and fail, so the
   documented reading is the only one that makes the artifact coherent; the claim
   states it and the code matches it.
5. **Strict improvement, not subsumed.** 101 > 87, margin 14; `{0,2,7}` is a single
   Table 3 cell, still open, and no broader claim (e.g. exact value, or the general
   Hales–Jewett number) is made. Nothing here is subsumed by the `{0,1,3}` example.

## Non-blocking oddities noted

- Caption says "last three rows" while Appendix D carries four three-colour
  witnesses ({0,1,5} included); the `{0,2,7}` cell is unaffected and is still the last
  row, still open.
- Extract's bracketed line ranges are one line wider than the visible content in two
  places (Table 3, Appendix D) — consistent with a dropped trailing blank, not with
  invented text.
- Appendix D ends on a running footer "the electronic journal of combinatorics 30
  (2023), #P00", unusual for a 2026 preprint. It does not bear on the bound or its
  status, and I judged only the saved bytes.

## Verdict

All three conjuncts hold on the saved evidence, the off-by-one is right (100 points ->
`>= 101`), the baseline `>= 87` is genuine and open, and the improvement is one table
cell by 14. Nothing wider is claimed.

confirmed_scope: On the saved extract of arXiv:2606.22155v2, Table 3 and Remark 30 list G3({0,2,7}) as open at >= 87 with an 86-cell Appendix D witness that I re-verified valid, and colouring_100.txt is a verified 100-cell 3-colouring of 0..99 containing no monochromatic {c,c+2k,c+7k} with k >= 1, hence G3({0,2,7}) >= 101, an improvement of that one open cell by 14.

pass: true
