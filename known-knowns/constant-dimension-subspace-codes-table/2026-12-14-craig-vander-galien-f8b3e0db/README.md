# A_2(12,4;4)

## What

The matrices specified by `code.json` give 21,261,465 distinct four-dimensional subspaces of GF(2)^12 with all pairwise intersection dimensions at most 2, proving A_2(12,4;4) >= 21261465.

**[VerifyHash v1.0.0](https://doi.org/10.5281/zenodo.25150216) supplied the 5,005 four-spaces used as the seed under the MIT license.** We paired 15 disjoint collections of planes with individual tail points. The four layers contribute 20,500,480 seed graphs, 749,248 words from planes, 11,736 from partial line spreads and 1 word inside the tail.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this directory.

Use Python 3.10 or later and a C++17 compiler (GCC or Clang). The last line should be `PASS`. A local check took 0.65 seconds. The checker rules out a shared three-space for every pair by exact block and incidence tests. The package includes a generator for any matrix by index. Two full enumerations also found 318,921,975 distinct three-space incidences. See `RUN_IT_YOURSELF.md` for the exact reproduction commands.

## Compared to

The [Bayreuth capture](https://web.archive.org/web/20260315053156id_/https://subspacecodes.uni-bayreuth.de/table/2/12/4/4/) for `A_2(12,4;4)` gives 19,676,797 to 27,222,741. It was captured on 2026-03-15 05:31:56 UTC and retrieved at 2026-12-14T01:53:36Z. The live server timed out. The capture date matches the Wayback availability service. [Li and Fu, Table II](https://arxiv.org/pdf/2502.12518#page=36) give 19,748,694. The earlier code in [Craig Vander Galien’s v1.3 archive](https://doi.org/10.5281/zenodo.25167942) has 20,236,413 words.

The first family of [Lao, Chen, Li and Lyu](https://doi.org/10.1109/TIT.2023.3255929) as stated by [Li and Fu, Theorem 2](https://arxiv.org/pdf/2507.07842#page=13) uses one class of compatible planes for this comparison. Even allowing 1,493 planes, its plane term is at most 1,493 × 256 = 382,208. Our plane layer alone exceeds this by 367,040. This comparison fixes the seed and compares only the plane terms.

## Not claimed

This is a lower bound. Optimality and priority of the general method remain open. The comparison covers the accessible sources in the novelty report. Some recent journal tables could only be checked through summaries.

## Credits

Craig Vander Galien ([CraigVG](https://github.com/CraigVG)) directed the work. The construction uses [Heinlein and Kurz’s coset construction](https://arxiv.org/abs/1512.07634) and [Etzion and Silberstein’s echelon–Ferrers method](https://arxiv.org/abs/0807.4846). [Heinlein, Kiermaier, Kurz and Wassermann](https://arxiv.org/abs/1601.02864) maintain the tables.

AI disclosure — OpenAI Codex assisted with construction, verification and preparation. Google Gemini independently checked the mathematical result. The three panel reports come from fresh Codex contexts.

Source code is AGPL-3.0. Original text and data are CC BY 4.0 under the [project licensing terms](https://github.com/elder-plinius/V3R1T4S/blob/main/LICENSING.md). The seed retains VerifyHash’s MIT terms. Its copyright and permission notice are in `VerifyHash-LICENSE.txt`.
