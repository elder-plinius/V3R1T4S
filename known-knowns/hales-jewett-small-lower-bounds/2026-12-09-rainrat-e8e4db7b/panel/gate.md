status: CONFIRMED_PARTIAL
confirmed_scope: A 3-colouring of the 97 consecutive integers {0,...,96} with no monochromatic homothet {b, b+k, b+7k} (k >= 1) is exhaustively verified (624 homothets, 0 monochromatic), which proves G_3({0,1,7}) >= 98 and so strictly improves the published lower bound G_3({0,1,7}) >= 87 that arXiv:2606.22155 lists as open; the exact value of G_3({0,1,7}) remains undetermined.

## Panel

Three fresh-context reviewers, each seeing only `claim/`:

| lens | file | verdict |
|---|---|---|
| REPRODUCE | `reproduce.md` | pass: true |
| NOVELTY | `novelty.md` | pass: true |
| CRITERION | `criterion.md` | pass: true |

## What each found

- **REPRODUCE** wrote its own checker from Definition 18 before reading ours, enumerated
  the triples three structurally different ways (all agreeing on 624), and proved the
  file-format reading by discriminating tests: swapping the position field gives 44
  monochromatic triples, while junk in the middle fields leaves the count unchanged.
  Controls caught planted triples, duplicate positions, a dropped line and an
  out-of-range colour.
- **NOVELTY** checked the certificate repository, both its releases, its
  `sat_campaign/results.json` run database (key `0,1,7:r3`, N = 40-86 only), the
  author's newer Zenodo assets, arXiv full texts from 2024 to now, the OpenAlex
  citation graph, this repo's trophy case, known-knowns and 900 recent PRs.  No
  longer `{0,1,7}` window exists anywhere.  It also tested trivial-edit derivations:
  no colour permutation of the published 81/86-cell strings matches ours, our object
  is not a colour-merge of our own 98-point `{0,1,3}` object, and no period <= 48
  colouring fits.
- **CRITERION** verified the extract's internal consistency, rebuilt the Appendix D
  witness from the extract and reproduced the paper's `>= 87` with the same checkers
  (486 homothets), then confirmed 97 points => `G_3 >= 98` strictly beats 87 and that
  the cell is its own table row (reflection gives `{0,6,7}`, a different set).

## Status of the published bound

The author's own run database records SAT colourings from 40 up to 86 cells and never
attempts N >= 87, so the published `>= 87` is where their campaign stopped; the
novelty reviewer recorded this as a qualification on impressiveness, not on validity.

## Note on the evidence file

`claim/paper_extracts.txt` is a verbatim extract of Table 3, its caption, Remark 30
and Appendix D, cut from the full text whose sha256 is recorded in
`claim/status_source.md`.  No source was re-fetched: the last retrieval was
2026-12-04 and the seven-day window ends 2026-12-11.
