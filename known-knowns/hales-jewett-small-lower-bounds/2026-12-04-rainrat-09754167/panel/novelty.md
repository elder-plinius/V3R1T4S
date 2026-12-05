context: independent reviewer (fresh context)

# Novelty skeptic — `G_4({0,1,3}) >= 99`

## Primary status (fetched once, no retry)

- URL: `https://arxiv.org/abs/2606.22155`
- At `2026-12-04T20:16:40Z`: HTTP **200**, 0.124 s, 43,532 bytes,
  sha256 `178061cbfe006aeb27f49cf902abdd5f7dfa96f14ecfc63b8689680a8f14d9e0`
  (matches the hash recorded in the-record-we-beat/record.md).
- Value quoted from the fetched page: “a Rado reading gives
  `G_4({0,1,3}) >= 94` and `R_4(z+2x=3y) >= 59`”.
- The paper PDF (also fetched once) states:
  “Theorem 28 … (i) `G4({0, 1, 3}) ⩾94`: the 4-coloring of `{0, . . . , 92}` …
  contains no monochromatic homothet `{b, b+k, b+3k}`, `k ⩾1`
  (verified exhaustively)”, and
  “Remark 30 … the standing `G4({0, 1, 3}) ⩾94`, whose windows `N = 94, 95`
  resisted both the portfolio and the local search.”

So the published bar is **94**; the claim’s **99** is strictly higher. The only
novelty question is whether anything newer already contains a 95+ window.

## Literature, last 24 months (Dec 2024 – Dec 2026)

arXiv API queries, all sorted by submission date descending and filtered to
`>= 2024-12`: `"Gallai homothety"`, `"Gallai homothety numbers"`,
`"Gallai number"`, `"homothet" AND Gallai`, `"homothetic copies" AND Gallai`,
`"homothety-avoidance"`, `"one-weight" AND Gallai`, `"Hales-Jewett"`,
`"Rado number"`, `"Rado numbers"`, `"z+2x=3y"`, and `au:Mouhib`.

Papers read and checked for the actual value:

- `2606.22155` (v2, status source): 94 only; 93-point witness.
- `2607.02226` (preliminary version): no 4-colour Gallai value (zero `G4`
  occurrences); only the G2/G3 values.
- `2611.22205`: HJ / van der Waerden lower bounds; its `0,1,3` is only part of
  the HJ set `{0,1,3,11}`; no Gallai homothety number.
- `2612.00469`: HJ upper bounds and bracket ceilings; no `G_4`.
- `2607.18111`, `2607.14732`, `2604.23766`, `2611.41764`, `2607.24413`,
  `2607.27582`: no `G_4({0,1,3})` (theoretical HJ/Ramsey or different bounds).
- `2512.23303` (Dec 2025): Gallai numbers for finite grids (triangles,
  squares, rectangles); no 1D `{0,1,3}` value.
- Citations of `2606.22155`: Semantic Scholar returns 4 (all checked above);
  OpenAlex returns 6, adding two Zenodo items — “The seventh ternary density
  Hales–Jewett number” and “A quadratic lower bound for intervals in the
  Hales–Jewett theorem” — both unrelated to 4-colour `{0,1,3}`. (The Zenodo API
  itself returned HTTP 403; their abstracts were read through OpenAlex, which
  was enough to exclude them.)
- Mouhib’s master’s thesis (76 pp): same 93-point certificate, `G4 >= 94`.
- The Aug 2026 Ideosphere paper “Signed and unsigned Gallai homothety numbers
  of three-point sets” also records `G4(0,1,3) >= 94` as known data, with no
  larger value.

**No published or online value above 94 was found.**

## Code and release assets

- `ysmouhib/hj-certificates`: main tree, tags `v1.0.0`/`v2.0`/`v2.0.0`, and
  releases `v1.0.0`/`v2.0.0` (no assets). The largest 4-colour `{0,1,3}` objects are
  `certificates/gallai_013_window93.txt` (93 points) and
  `sat_campaign/gallai_4_0_1_3_avoid_93.txt` (93 points); no 94+ window. One
  branch; the 16-commit history has no deleted 95/98 certificate.
- `ysmouhib/hj-vdw-reproducibility` (pushed 2026-12-03, 325 files): no Gallai
  `{0,1,3}` certificate.
- V3R1T4S (both local copies): `TROPHY_CASE.md` and `known-knowns/` contain no
  Gallai/Hales/HJ entry. GitHub open+closed PR search (`gh search prs` and the
  `is:pr` issue search) for `gallai`, `hales`, `homothet`: **0**; local
  branches: none. The only `G4`/`013` PR hits are unrelated targets (antichess,
  fmm, spherical codes).
- Web/repo search found no other certificate repository for this cell.

## Object versus the published objects

- The object is 98 points (`{0,...,97}`), five points longer than the published
  93-point witness; the derived bound is `G_4 >= 99` versus `>= 94`. This is a
  strict improvement, not a tie.
- **Not a trivial edit of the published object.** At offset 0 it differs in
  65 of the 93 overlapping positions. No contiguous 93-window of the 98 object
  equals the published witness under any of the 24 colour permutations, forward
  or reversed, at any offset 0..5. There is no exact period `p <= 49`
  (so it is not a repetition of a shorter block).
- **Neighbouring cells** (`G_3({0,1,3})=42`, `G_3({0,1,4})=57`, the two-colour
  values, the Rado 58-window): different colour counts and/or lengths; a
  4-colouring of 98 points cannot be a deletion, restriction, relabelling or
  symmetry of those. The 98 object also contains monochromatic injective
  solutions of `z+2x=3y`, so it is not a reuse of the solution-free Rado object.
- **Independent verification:** the shipped Python and C checkers both report
  1552 homothets and 0 monochromatic; my own direct `{0,1,3}` enumeration over
  all `b,k` also found 0. Positions are exactly `0..97`, each once.
- Minor, non-blocking wording: the claim statement says a 98-point colouring “proves
  `G_4 > 97`”; the tight statement is `G_4 > 98` (i.e. `>= 99`). The headline
  99 is correct.

## Verdict

The claim strictly improves the published `G_4({0,1,3}) >= 94` to `>= 99` with
an exhaustively verified, non-trivially-different object, and neither the last
24 months of literature, the certificate repositories and their releases/tags,
nor this repo’s trophy/known-knowns/PR record contains a 95+ window for this
cell. A tie would not pass; this is a strict five-point improvement.

pass: true
