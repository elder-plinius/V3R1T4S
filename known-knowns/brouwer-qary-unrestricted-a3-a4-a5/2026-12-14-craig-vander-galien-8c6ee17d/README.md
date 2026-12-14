## What

For unrestricted ternary codes of length 13 and minimum Hamming distance at least 6, the maximum size satisfies A3(13,6) ≤ 1416.

The q-ary target’s partial win p2 applies. A conic search supplied the weights. Each fixed square expands to a rational linear inequality in ordered counts, giving a finite LP infeasibility certificate.

## Check it yourself

From the repository root, run

```sh
cd known-knowns/brouwer-qary-unrestricted-a3-a4-a5/2026-12-14-craig-vander-galien-8c6ee17d
sh verify-it-yourself/run_checks.sh
```

The checks use Python 3.10 or later and its standard library. Allow about 2 seconds on a laptop. The last line should read `PASS`.

Sum squares over centers outside disjoint radius-two balls, both at the original length and after every one-coordinate deletion. These inequalities supplement the ordered-triple constraints. Both computations exclude 1,417 words. Any larger code would contain a subset of that size.

## Compared to

[A. E. Brouwer’s table](https://aeb.win.tue.nl/codes/ternary-1.html) gave 1,449 as the upper endpoint for A3(13,6) at 2026-12-14T05:14:31Z. [Dion Gijswijt, Alexander Schrijver and Hajime Tanaka, Table 1 (2006)](https://diamhomes.ewi.tudelft.nl/~dgijswijt/papers/nonbinarycodes.pdf#page=13) give 1,449.

## Not claimed

This proves an upper bound only. The maximum remains undetermined. No claim of a new general method or adoption by the table maintainer is made.

## Credits

Craig Vander Galien ([CraigVG](https://github.com/CraigVG)). The fiber inequalities build on [Hashimoto’s work on nonbinary codes](https://doi.org/10.5281/zenodo.24912279).

AI disclosure. OpenAI Codex produced the certificate and prepared the submission under Craig’s direction. Google Gemini independently checked the mathematics. Three fresh Codex contexts reviewed reproduction, novelty and the criterion.

Source code is licensed under AGPL-3.0. Original data, certificates and documentation are licensed under CC BY 4.0 under the [V3R1T4S terms](https://github.com/elder-plinius/V3R1T4S/blob/main/LICENSING.md).
