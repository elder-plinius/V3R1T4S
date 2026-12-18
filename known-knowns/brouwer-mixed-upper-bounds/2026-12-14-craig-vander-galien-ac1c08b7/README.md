## What

For unrestricted codes of length 14 with 10 binary coordinates and 4 ternary coordinates and minimum Hamming distance at least 3, the maximum size satisfies N(10,4,3) ≤ 4080.

This is a charter target for upper bounds under [the kit’s published-definition rule](https://github.com/elder-plinius/V3R1T4S/blob/main/kit/CHARTER.md). The mixed-code bank entry concerns constructions. Here m counts binary positions and n counts ternary positions.

## Check it yourself

From the repository root, run

```sh
cd known-knowns/brouwer-mixed-upper-bounds/2026-12-14-craig-vander-galien-ac1c08b7
sh verify-it-yourself/run_checks.sh
```

The checks use Python 3.10 or later and its standard library. Allow about 6 seconds on a laptop. The last line should read `PASS`.

Count ordered triples by their column patterns. Combine character, projection, fixed-pair and square inequalities with the exact pair-count identities. The two checkers reconstruct the coefficients independently. Both computations exclude 4,081 words. Any larger code would contain a subset of that size.

## Compared to

[A. E. Brouwer’s table](https://aeb.win.tue.nl/codes/23codes.html) gave 4,081 as the upper endpoint for N(10,4,3) at 2026-12-14T05:14:32Z. [Bart Litjens, Table 1 (2018)](https://arxiv.org/pdf/1606.06930#page=10) gives 4,081, marked in purple by Brouwer.

## Not claimed

This proves an upper bound only. The maximum remains undetermined. No claim of a new general method or adoption by the table maintainer is made.

## Credits

Craig Vander Galien ([CraigVG](https://github.com/CraigVG)). The mixed table builds on [A. E. Brouwer, H. O. Hämäläinen, P. R. J. Östergård and N. J. A. Sloane (1998)](https://neilsloane.com/doc/Me226.pdf). The fiber inequalities build on [Hashimoto’s work on nonbinary codes](https://doi.org/10.5281/zenodo.24912279).

AI disclosure. OpenAI Codex produced the certificate and prepared the submission under Craig’s direction. Google Gemini independently checked the mathematics. Three fresh Codex contexts reviewed reproduction, novelty and the criterion.

Source code is licensed under AGPL-3.0. Original data, certificates and documentation are licensed under CC BY 4.0 under the [V3R1T4S terms](https://github.com/elder-plinius/V3R1T4S/blob/main/LICENSING.md).
