context: fresh-context AI reviewer within this run

# Novelty — `G_3({0,1,7}) >= 98` (97-cell colouring)

## The bar, quoted from the saved evidence

`claim/paper_extracts.txt`, Table 3 (three colours), full-text lines 13–15:

```
{0, 1, 7}
⩾87
open
```

So the published value is **⩾87** and the status word is **open**, and the
caption says the last three rows are "certified avoidance colorings (Appendix D);
their refutations lie beyond the present compute budget." Appendix D gives the
86-cell witness (`G3({0, 1, 7}) ⩾87: no monochromatic homothet on 86 cells`).
The neighbouring rows are `{0,1,6}` ⩾82 (81 cells) and `{0,2,7}` ⩾87 (86 cells).
I reused this evidence and did not re-fetch `arXiv:2606.22155` (7-day rule).

## What I checked

1. **Certificate repository `ysmouhib/hj-certificates`** (default branch, tags,
   releases, full file tree). Releases `v1.0.0` and `v2.0.0` carry **no assets**,
   so there is no separate SAT-run database release. In-tree:
   `sat_campaign/gallai_3_0_1_7_avoid_86.txt` (86 cells) and
   `sat_campaign/results.json` key `0,1,7:r3` with entries only at
   **N = 40…86** — no 87+ row, no 97 entry. Zenodo DOI 10.5281/zenodo.21537624
   resolves to **v2.0.0, issued 2026-07-24**, the same campaign; same ceiling.
2. **The author's later repositories and assets** (these post-date the paper):
   `hj-vdw-reproducibility` (pushed 2026-12-08, 417 files) — no Gallai
   homothety certificates at all; the Hales–Jewett Explorer site (v2.16), whose
   data file cites `2611.22205` and `2612.00469`, and Zenodo
   **10.5281/zenodo.24861932 (v2.15.0, 2026-12-07)** — all about HJ upper
   bounds, bracket ceilings and Lean material, no 1-D Gallai table.
3. **arXiv, 2024-12 → now** (listing queries, not a re-fetch of the status
   paper): `"Hales-Jewett"` (40 hits) and `"Gallai" AND "homothet"`. Every hit
   from 2026-11-01 onward was read in full text: `2611.22205`, `2612.00469`,
   `2611.00837`, `2611.00794`, `2611.41764`, `2611.33136`; plus
   `2607.18111`, `2607.14732`, `2604.23766`, `2512.23303`. All have **zero**
   occurrences of "Gallai" as a homothety number and no `{0,1,7}` row.
   `2611.22205` improves Hales–Jewett cells only (power-residue / Rabung
   construction), not `G_r(S)`.
4. **Citation graph of 2606.22155** (OpenAlex): 6 citing works, all identified
   above; nothing tabulates `G_3({0,1,7})`. The arXiv metadata confirms **v2
   (2026-07-24) is still the latest version**, so no v3 table supersedes it.
5. **This repository**: `TROPHY_CASE.md` lists 53 rows across 6 families and
   `known-knowns/` holds 47 families; neither contains any Hales–Jewett or
   Gallai-homothet record. Of the 900 most recent pull requests (open + closed),
   the only HJ-family claim is **#1351**, merged 2026-12-06, for a *different
   cell* (`G_4({0,1,3}) >= 99`, a 98-point 4-colouring). No PR carries a
   `{0,1,7}` window.
6. **Other code/assets reachable**: GitHub repository search for
   `hales-jewett` (10 repos) and `gallai homothety` (0). `alexanderlvdi/new-records-2026-11`
   (2026-12-04) holds HJ power-residue certificates only; `njfarnsworth/Hales-Jewett-SAT`
   is CNF generators, no certificates; `8xp4jtb47i5h/hj33-lean` is HJ(3,3).

## What I found

Nothing anywhere reports a `{0,1,7}` avoidance window above **86 cells**
(`>= 87`). The best known object is still the paper's Appendix-D 86-string, whose
own copy is `sat_campaign/gallai_3_0_1_7_avoid_86.txt`. No lower bound above 87
appears in the paper, its certificate repo, its later releases, the Nov/Dec 2026
preprints, or this repository.

## Trivial-edit test (the claim's 97-cell object)

- A 97-cell object cannot be a restriction, deletion or relabelling of an
  86-cell published object — it is strictly *longer*, so those operations cannot
  manufacture it.
- Tested anyway: none of the three published 86/81-cell Appendix-D strings
  (`{0,1,7}`, `{0,1,6}`, `{0,2,7}`) appears in the 97-string under any of the 6
  colour permutations; the closest fixed-window alignment still differs in
  48–60 positions.
- Not a projection of this repository's own 98-point `{0,1,3}` 4-colouring
  (PR #1351): no surjective 4→3 colour merge, under any colour permutation and
  either offset, reproduces the 97-string.
- No short period (none ≤ 48) and no residue-class construction: a colouring
  constant on `n mod m` would fail at once, since `{c, c+k, c+7k}` with `k = m`
  is monochromatic in it. So there is no trivial periodic family behind the
  bound.
- Independent count (my own code): 624 homothets `{c, c+k, c+7k}` with
  `7k <= 96`, **0 monochromatic** — the object is a genuine 97-window.

## Limits of this check

- `arXiv:2606.22155` itself was not re-fetched (last retrieval 2026-12-04,
  window ends 2026-12-11); the v2-remains-latest claim comes from arXiv metadata,
  not from the saved page.
- The Zenodo REST API returned HTTP 403; Zenodo details were read through DOI
  content negotiation (both DOIs resolved, HTTP 200).
- Absence of a longer window is an absence-of-evidence result over the channels
  above; it cannot cover unindexed private or non-arXiv material.

## Verdict

The claim's `>= 98` strictly beats the best known `>= 87` by eleven, beats the
two neighbouring rows (82 and 87) as well, and is not obtainable by any trivial
edit, symmetry, or periodic construction of a published object. A tie would not
be a record; this is not a tie.

pass: true
