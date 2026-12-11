context: fresh-context AI reviewer within this run

# Novelty skeptic — `G_3({0,2,7}) >= 101`

## Primary status: cached bytes only (no re-fetch)

- URL: `https://arxiv.org/abs/2606.22155`
- Fetch time recorded and reused: `2026-12-04T17:55:16Z`, HTTP 200
- Saved file `claim/status_page.html`, 43,532 bytes, sha256
  `178061cbfe006aeb27f49cf902abdd5f7dfa96f14ecfc63b8689680a8f14d9e0` — I recomputed it
  and it matches `claim/status_source.md`. The copy in `data/` is byte-identical.
  Inside the seven-day window, so I did not re-fetch.

**Provenance correction.** The saved page is the arXiv *abstract* page. It contains
no table at all (no `Table 3`, no `Appendix D`, no `{0,2,7}`), so
`claim/status_source.md` attributes the row to the wrong artefact. The exact row is
in the paper text saved with the same fetch, `data/arxiv_2606.22155.txt`
(sha256 `e9d63187…400c056`, v2 of 2026-07-24), Table 3:

> {0, 2, 7} | ⩾87 | open

with the caption “The last three rows are certified avoidance colorings
(Appendix D); their refutations lie beyond the present compute budget”, and
Remark 30 lists “G3({0, 1, 6}) ⩾82, G3({0, 1, 7}) ⩾87 and G3({0, 2, 7}) ⩾87
(certified colorings, no refutation yet)”. The two artefacts do not contradict each
other (the abstract links to that paper), so no re-fetch was warranted.

Appendix D, verbatim, is the bar to beat — 86 cells:

> G3({0, 2, 7}) ⩾87: no monochromatic homothet on 86 cells:
> 01211212012010002111100222201210020020212
> 21101120100202222100110220201110120220101
> 1211

## What I checked for a longer `{0,2,7}` window

- **The paper's own record.** Table 3 / Remark 30 / Appendix D: 86 cells only. No
  claim of any longer window, and no refutation attempted.
- **The author's release assets.** `ysmouhib/hj-certificates` main tree (cached
  tree listing), the Zenodo v2.0.0 archive, and the raw `sat_campaign/results.json`
  run database. For key `0,2,7:r3` it records SAT at every N from 40 to 86 and
  nothing above 86; the only certificate is `gallai_3_0_2_7_avoid_86.txt`. The
  campaign simply stopped — the published 87 was never pushed.
- **Last 24 months of literature.** arXiv API (`"homothety number"`,
  `"Gallai homothety"`) returns only Mouhib's `2606.22155` and its superseded
  `2607.02226`. Read for content: `2611.22205` (no Gallai content at all),
  `2612.00469` (upper bounds only), `2607.18111` (HJ variants, no Gallai windows).
  OpenAlex citing works of `2606.22155` are those four plus two Zenodo items
  (density HJ; interval lower bound), none of which touch `{0,2,7}`. I also fully
  text-checked the newest neighbouring preprint, Horton’s Zenodo item of
  **2026-12-06** (“24 new lower bounds for van der Waerden and Hales–Jewett
  numbers”): zero occurrences of “Gallai”, “homothet”, `G_3` or `0,2,7`; its
  certificates are van der Waerden. No competing 1-D Gallai window.
- **This repo.** `TROPHY_CASE.md` lists six families and contains no Gallai/HJ
  row. `known-knowns/` has `hales-jewett-small-lower-bounds` with one entry only,
  the 2026-12-04 `G_4({0,1,3}) >= 99` package; `known-unknowns/record-tables/`
  lists `{0,2,7} >= 87` as an unimproved target. GitHub PRs on the bank repo
  (open and closed, title and body search for `hales-jewett`, `gallai`, `0,2,7`):
  only #1351, the merged `G_4` claim. No `{0,2,7}` PR, and no local branch or
  stash with one.
- **Sibling work in this run.** The other claim here is `{0,1,7} >= 98`; the
  `{0,2,7}` push logs stop at a 100-point witness, and all twelve saved
  101-point “best” files carry exactly one violating triple under my own
  enumeration, so nothing longer exists here either (likely 101 is the true
  value, i.e. the claim is within one of optimal).

## Object versus the published object

- Not a deletion, restriction, relabelling or symmetry of the 86-cell certificate:
  the longest common prefix with the paper’s string is **0** characters, and the
  object is a different 100-point colouring (counts 35/32/33).
- Not derivable from a neighbouring cell. Lemma 21 affine covariance
  `G_r(cS+d) = c(G_r(S)-1)+1` only rescales, and `gcd(2,7)=1`, so `{0,2,7}` is
  primitive: no published smaller set generates it. Monotonicity runs the wrong
  way (avoiding a superset would help; none is published), and the published
  three-colour neighbours are exact or weaker: `{0,1,3}=42`, `{0,1,4}=57`,
  `{0,1,5}=70`, `{0,2,5}=77`, `{0,1,6}>=82`, `{0,1,7}>=87`.
- Checked independently: positions are exactly 0..99 once each, 665 homothetic
  triples `{c,c+2k,c+7k}`, 0 monochromatic, by the shipped Python checker, the
  shipped C checker, and my own enumeration. I also re-verified the paper’s
  86-cell string under the same definition (0 monochromatic), so the comparison
  is apples to apples.

## Verdict

`>= 101` strictly beats the published and distributed `>= 87` (86 cells → 100
cells), and no longer `{0,2,7}` window exists in the last 24 months of literature,
in the certificate repository, its Zenodo release and run database, in this
repo’s trophy case / known-knowns / PR history, or anywhere else I could reach.
The one honest qualification: 87 was a soft placeholder — the author’s own run
database never attempted N >= 87 — so this is a routine local-search extension of
a bound that was never pushed, not a conceptually new object. That lowers the
impressiveness, not the record: the object is new and the arithmetic is a strict
beat, not a tie.

pass: true
