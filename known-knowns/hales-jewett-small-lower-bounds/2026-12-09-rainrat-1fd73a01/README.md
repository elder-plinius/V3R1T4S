# Improved three-colour Gallai number: G_3({0,2,7}) >= 101

## What

A 3-colouring of the 100 consecutive integers {0,...,99} with no monochromatic homothet {b, b+2k, b+7k} (k >= 1) is exhaustively verified (665 homothets, 0 monochromatic), which proves G_3({0,2,7}) >= 101 and so strictly improves the published lower bound G_3({0,2,7}) >= 87 that arXiv:2606.22155 lists as open; the exact value of G_3({0,2,7}) remains undetermined.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`.  Laptop time: under a second.

## Compared to

| cell | this package | published | source | fetched (UTC) |
|---|---|---|---|---|
| G_3({0,2,7}) | >= 101 | >= 87 | https://arxiv.org/abs/2606.22155 (Table 3, Remark 30) | 2026-12-04T17:55:16Z |

A colouring of N consecutive integers with no monochromatic `{0,2,7}`-homothet
proves `G_3 > N`.  The published value is `>= 87`; this package gives 101.

## Not claimed

- The exact value of `G_3({0,2,7})` is not claimed.  A 101-point window resisted
  8 seeds x 300 s (best one violation); that is evidence, not proof, that the exact
  value is 101.
- No claim is made about `{0,1,7}`, `{0,1,6}` or any Hales-Jewett cell.
- No claim is made about the reflected shape or the Rado number.

## Credits

- Younes Mouhib, *Lower bounds for the Hales-Jewett numbers via symmetric and
  one-weight colorings*, arXiv:2606.22155, Table 3 and Remark 30.
- The certificate repository `ysmouhib/hj-certificates`.
- The V3R1T4S workspace and its bank entry `hales-jewett-small-lower-bounds`.
