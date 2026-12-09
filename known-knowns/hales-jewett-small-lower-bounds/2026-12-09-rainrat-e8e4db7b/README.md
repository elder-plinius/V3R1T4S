# Improved three-colour Gallai number: G_3({0,1,7}) >= 98

## What

A 3-colouring of the 97 consecutive integers {0,...,96} with no monochromatic homothet {b, b+k, b+7k} (k >= 1) is exhaustively verified (624 homothets, 0 monochromatic), which proves G_3({0,1,7}) >= 98 and so strictly improves the published lower bound G_3({0,1,7}) >= 87 that arXiv:2606.22155 lists as open; the exact value of G_3({0,1,7}) remains undetermined.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`.  Laptop time: under a second.

## Compared to

| cell | this package | published | source | fetched (UTC) |
|---|---|---|---|---|
| G_3({0,1,7}) | >= 98 | >= 87 | https://arxiv.org/abs/2606.22155 (Table 3, Remark 30, Appendix D) | 2026-12-04T17:55:16Z |

A colouring of N consecutive integers with no monochromatic `{0,1,7}`-homothet
proves `G_3 > N`.  The published value is `>= 87`, witnessed by the 86-cell
colouring printed in Appendix D; this package gives 98.  `paper_extracts.txt` in
`the-record-we-beat/` quotes the table row, the caption, Remark 30 and Appendix D
verbatim, with the full-text line numbers.

## Not claimed

- The exact value of `G_3({0,1,7})` is not claimed.  A 98-point window resisted
  8 seeds x 300 s (best one violation); that is evidence, not proof, that the exact
  value is 98.
- No claim is made about `{0,1,6}`, `{0,2,7}` or any Hales-Jewett cell.
- No claim is made about the reflected shapes (`{0,6,7}`, `{1,2,3}`) or the Rado
  number.

## Credits

- Younes Mouhib, *Lower bounds for the Hales-Jewett numbers via symmetric and
  one-weight colorings*, arXiv:2606.22155, Table 3, Remark 30 and Appendix D.
- The certificate repository `ysmouhib/hj-certificates`.
- The V3R1T4S workspace and its bank entry `hales-jewett-small-lower-bounds`.
