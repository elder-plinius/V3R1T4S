status: CONFIRMED_PARTIAL
confirmed_scope: A 3-colouring of the 100 consecutive integers {0,...,99} with no monochromatic homothet {b, b+2k, b+7k} (k >= 1) is exhaustively verified (665 homothets, 0 monochromatic), which proves G_3({0,2,7}) >= 101 and so strictly improves the published lower bound G_3({0,2,7}) >= 87 that arXiv:2606.22155 lists as open; the exact value of G_3({0,2,7}) remains undetermined.

## Panel

Three fresh-context reviewers, each seeing only `claim/`:

| lens | file | verdict |
|---|---|---|
| REPRODUCE | `reproduce.md` | pass: true |
| NOVELTY | `novelty.md` | pass: true |
| CRITERION | `criterion.md` | pass: true |

## What each found

- **REPRODUCE** rebuilt the object check from the definition and confirmed it with
  four independent implementations: 100 lines, positions 0..99 exactly once, 665
  homothets, 0 monochromatic, deterministic across hash seeds.  It flagged two
  packaging defects, both fixed after the review: the prose said "position colour"
  where the file has five fields (colour is the last), and the saved evidence file
  was the abstract page, which does not show Table 3.
- **NOVELTY** checked the author's repository tree, its Zenodo release and its SAT
  run database (`sat_campaign/results.json`, which stops at 86 cells), an arXiv
  search, the citing works, the trophy case, known-knowns and every pull request.
  No longer `{0,2,7}` window exists.  It recorded one honest qualification: the
  author's own run database never attempted N >= 87, so 87 was a placeholder and
  this is a routine local-search extension of an unpushed bound — a strict beat and
  a new object, but not a conceptually new construction.
- **CRITERION** verified all three conjuncts of `p1` against the verbatim Table 3
  extract and independently brute-forced the paper's 86-cell witness (486
  homothets, 0 monochromatic), fixing the N points => G >= N+1 convention at
  100 => 101.

## Note on the evidence correction

The first CRITERION attempt returned `pass: false` because the only saved status
file was the arXiv abstract, which cannot distinguish `G3 = 87` from `G3 >= 87`.
That was a real defect in our evidence, not in the object.  The evidence was
replaced with `claim/paper_extracts.txt`: verbatim Table 3, caption, Remark 30 and
Appendix D excerpts cut from the full text whose sha256 is recorded.  The CRITERION
lens was then re-run in a fresh context and passed.  The REPRODUCE and NOVELTY
reports were written before that replacement; both passed on the object and both
independently located and quoted the Table 3 row in the full text, which is the
same evidence the corrected extract carries.
