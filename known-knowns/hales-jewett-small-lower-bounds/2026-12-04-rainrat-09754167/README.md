# Improved four-colour Gallai number: G_4({0,1,3}) >= 99

## What

A 4-colouring of the 98 consecutive integers {0,...,97} with no monochromatic
homothet {b, b+k, b+3k} (k >= 1) is exhaustively verified (1552 homothets, 0
monochromatic), which proves G_4({0,1,3}) >= 99 and so strictly improves the
published lower bound G_4({0,1,3}) >= 94 that arXiv:2606.22155 lists as open; the
exact value of G_4({0,1,3}) remains undetermined.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`.  Laptop time: under a second.

## Compared to

| cell | this package | published | source | fetched (UTC) |
|---|---|---|---|---|
| G_4({0,1,3}) | >= 99 | >= 94 | https://arxiv.org/abs/2606.22155 (Theorem 28(i), Remark 30) | 2026-12-04T17:55:16Z |

A colouring of N consecutive integers with no monochromatic `{0,1,3}`-homothet
proves `G_4 > N`.  The published witness is `{0,...,92}` (93 points).  This package
gives 98 points, so the improvement is five.

## Not claimed

- The exact value of `G_4({0,1,3})` is not claimed.  A 16-way 300 s search at
  N=99 found no colouring (best one violation); that is evidence, not proof, that
  the exact value is 99.
- No Hales-Jewett colouring is claimed.  The symmetric `(3,3)` n=22 cell and
  `(4,2)` n=14 are untouched by this result.
- No claim is made about the reflected pattern `{0,2,3}` or about the Rado number
  `R_4(z + 2x = 3y)`.

## Credits

- Younes Mouhib, *Lower bounds for the Hales-Jewett numbers via symmetric and
  one-weight colorings*, arXiv:2606.22155, Definition 18, Theorem 28(i), Remark 30.
- The certificate repository `ysmouhib/hj-certificates`, whose
  `certificates/gallai_013_window93.txt` (https://github.com/ysmouhib/hj-certificates/blob/main/certificates/gallai_013_window93.txt, sha256 `c591ca040598fd5ec2d2a586acf563de3cbb87989bcade620e3c561ef9f6d23e`) is the published
  93-point baseline.
- The V3R1T4S workspace and its bank entry `hales-jewett-small-lower-bounds`.
