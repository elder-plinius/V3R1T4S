# A_2(8,3)

## What

The 6,412 matrices in `mixed8_6412.txt` give distinct subspaces of GF(2)^8 with minimum subspace distance 3, proving A_2(8,3) >= 6412.

**[VerifyHash v1.0.0](https://doi.org/10.5281/zenodo.25150216) supplied all 5,005 four-spaces under the MIT license.** We selected 704 planes and 701 five-spaces jointly, then added the zero space and the whole space.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this directory.

Use Python 3.10 or later. The last line should be `PASS`. A local check took 2.35 seconds. The checker computes all 20,553,666 pair distances from the binary spans. Keep the empty line in the object file. It represents the zero space. See `RUN_IT_YOURSELF.md` for the exact reproduction commands.

## Compared to

[Kurz, Table 8.1](https://arxiv.org/pdf/2112.11766) gives 5,687 to 9,191 for `A_2(8,3)` (retrieved 2026-12-14T01:53:18Z). Including both endpoints in [Heinlein and Kurz, §6](https://arxiv.org/pdf/1804.02219#page=10) gives 5,689. The new code exceeds the 5,897 words in [Craig Vander Galien’s v1.3 archive](https://doi.org/10.5281/zenodo.25167942) by 515. Four greedy orderings on the same VerifyHash seed reached at most 6,138, a gap of 274.

## Not claimed

This is a lower bound. Optimality and priority of the general method remain open. The comparison covers the accessible sources in the novelty report. Some recent journal tables could only be checked through summaries.

## Credits

Craig Vander Galien ([CraigVG](https://github.com/CraigVG)) directed the work. The mixed extension follows Daniel Heinlein and Sascha Kurz. For the separate use of mixed layers in constant-dimension constructions see [Lao, Chen, Li and Lyu](https://doi.org/10.1109/TIT.2023.3255929) as stated by [Li and Fu, Theorem 2](https://arxiv.org/pdf/2507.07842#page=13).

AI disclosure — OpenAI Codex assisted with construction, verification and preparation. Google Gemini independently checked the mathematical result. The three panel reports come from fresh Codex contexts.

Source code is AGPL-3.0. Original text and data are CC BY 4.0 under the [project licensing terms](https://github.com/elder-plinius/V3R1T4S/blob/main/LICENSING.md). The seed retains VerifyHash’s MIT terms. Its copyright and permission notice are in `VerifyHash-LICENSE.txt`.
