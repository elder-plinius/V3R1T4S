# A_2(17,4;4)

## What

The matrices specified by `code.json` give 701,770,683,705 distinct four-dimensional subspaces of GF(2)^17 with all pairwise intersection dimensions at most 2, proving A_2(17,4;4) >= 701770683705.

**[VerifyHash v1.0.0](https://doi.org/10.5281/zenodo.25150216) supplied the 5,005 four-spaces used as the seed under the MIT license.** We paired 9 disjoint collections of planes with different leading positions of tail points. The four layers contribute 671,759,728,640 seed graphs, 29,538,451,456 words from planes, 472,464,640 from partial line spreads and 38,969 words inside the tail.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this directory.

Use Python 3.10 or later and a C++17 compiler (GCC or Clang). The last line should be `PASS`. A local check took 0.61 seconds. The checker rules out a shared three-space for every pair by exact block and incidence tests. The package includes a generator for any matrix by index. The full list is specified by the certificate and is never sampled to establish the bound. See `RUN_IT_YOURSELF.md` for the exact reproduction commands.

## Compared to

The [Bayreuth capture](https://web.archive.org/web/20251007002503id_/http://subspacecodes.uni-bayreuth.de/table/2/17/4/4/) for `A_2(17,4;4)` gives 644,770,526,929 to 893,414,547,481. It was captured on 2025-10-07 00:25:03 UTC and retrieved at 2026-12-14T01:53:43Z. The live server timed out. The capture date matches the Wayback availability service. [Li and Fu, Table 2](https://arxiv.org/pdf/2507.07842#page=22) give 649,866,384,350. The earlier code in [Craig Vander Galien’s v1.3 archive](https://doi.org/10.5281/zenodo.25167942) has 672,232,340,409 words.

The first family of [Lao, Chen, Li and Lyu](https://doi.org/10.1109/TIT.2023.3255929) as stated by [Li and Fu, Theorem 2](https://arxiv.org/pdf/2507.07842#page=13) uses one class of compatible planes for this comparison. Even allowing 1,493 planes, its plane term is at most 1,493 × 16,777,216 = 25,048,383,488. Our plane layer alone exceeds this by 4,490,067,968. This comparison fixes the seed and compares only the plane terms.

## Not claimed

This is a lower bound. Optimality and priority of the general method remain open. The comparison covers the accessible sources in the novelty report. Some recent journal tables could only be checked through summaries.

## Credits

Craig Vander Galien ([CraigVG](https://github.com/CraigVG)) directed the work. The construction uses [Heinlein and Kurz’s coset construction](https://arxiv.org/abs/1512.07634) and [Etzion and Silberstein’s echelon–Ferrers method](https://arxiv.org/abs/0807.4846). [Heinlein, Kiermaier, Kurz and Wassermann](https://arxiv.org/abs/1601.02864) maintain the tables. The inner code is the dimension-9 witness in [Vander Galien’s collection](https://doi.org/10.5281/zenodo.25161089), repacked as binary differences.

AI disclosure — OpenAI Codex assisted with construction, verification and preparation. Google Gemini independently checked the mathematical result. The three panel reports come from fresh Codex contexts.

Source code is AGPL-3.0. Original text and data are CC BY 4.0 under the [project licensing terms](https://github.com/elder-plinius/V3R1T4S/blob/main/LICENSING.md). The seed retains VerifyHash’s MIT terms. Its copyright and permission notice are in `VerifyHash-LICENSE.txt`.
