## What

For unrestricted codes of length 9 with 1 binary coordinate and 8 ternary coordinates and minimum Hamming distance at least 3, the maximum size satisfies N(1,8,3) ≤ 656.

This is a charter target for upper bounds under [the kit’s published-definition rule](https://github.com/elder-plinius/V3R1T4S/blob/main/kit/CHARTER.md). The mixed-code bank entry concerns constructions. Here m counts binary positions and n counts ternary positions.

## Check it yourself

From the repository root, run

```sh
cd known-knowns/brouwer-mixed-upper-bounds/2026-12-14-craig-vander-galien-f236e740
sh verify-it-yourself/run_checks.sh
```

The checks use Python 3.10 or later and its standard library. Allow about 2 seconds on a laptop. The last line should read `PASS`.

Count ordered pairs by their two component distances. For each split of the coordinates the product of two consecutive integers formed from shell counts is nonnegative. The certificate combines these inequalities with character bounds. Both computations exclude 657 words. Any larger code would contain a subset of that size. A separate short proof appears in HAND_PROOF.md.

## Compared to

[A. E. Brouwer’s table](https://aeb.win.tue.nl/codes/23codes.html) gave 666 as the upper endpoint for N(1,8,3) at 2026-12-14T05:14:32Z. Splitting on the bit also gives 666 from [Brouwer’s ternary bound](https://aeb.win.tue.nl/codes/ternary-1.html) of 333 at length eight and distance three.

## Not claimed

This proves an upper bound only. The maximum remains undetermined. No claim of a new general method or adoption by the table maintainer is made.

## Credits

Craig Vander Galien ([CraigVG](https://github.com/CraigVG)). The mixed table builds on [A. E. Brouwer, H. O. Hämäläinen, P. R. J. Östergård and N. J. A. Sloane (1998)](https://neilsloane.com/doc/Me226.pdf).

AI disclosure. OpenAI Codex produced the certificate and prepared the submission under Craig’s direction. Google Gemini independently checked the mathematics. Three fresh Codex contexts reviewed reproduction, novelty and the criterion.

Source code is licensed under AGPL-3.0. Original data, certificates and documentation are licensed under CC BY 4.0 under the [V3R1T4S terms](https://github.com/elder-plinius/V3R1T4S/blob/main/LICENSING.md).
