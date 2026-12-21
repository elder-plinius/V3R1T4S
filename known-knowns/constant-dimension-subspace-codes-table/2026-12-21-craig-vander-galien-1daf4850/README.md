# A_2(8,4;3)

## What

The 1,353 binary 3x8 generator matrices in codewords.txt have rank 3 over GF(2) and specify 1,353 distinct three-dimensional subspaces of GF(2)^8 whose 914,628 unordered pairs all have intersection dimension at most 1 (minimum subspace distance at least 4), establishing the lower bound A_2(8,4;3) >= 1353.

The code is a union of 21 orbits of length 63, one of length 9, and one of length 21 under the cyclic group of order 63 acting on GF(64) + GF(4).

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this directory.

Use Python 3.8 or later (standard library only). The last line should be `PASS`. A local check took 0.14 seconds. Both `verify_a2_843.py` (RREF, 9,471 distinct 2-spaces, and all 914,628 unordered pairs) and `exterior.py` (Plücker trivectors and 2-vectors) check `object/codewords.txt` directly. See `RUN_IT_YOURSELF.md` for exact verification, orbit-certificate regeneration (`how-we-built-it/certificate.py --emit`), and search replay commands.

## Compared to

- Archived Bayreuth subspace codes table ([2026-03-15 Wayback capture](https://web.archive.org/web/20260315045032id_/https://subspacecodes.uni-bayreuth.de/table/2/8/4/3/), retrieved 2026-12-21T21:44:25Z after the live server timed out): lower bound **1,326** (Östergård, ALCOMA15; Braun, Östergård and Wassermann 2018), upper bound **1,493**. Gain: **+27**.
- Kurz survey ([arXiv:2112.11766v3](https://arxiv.org/abs/2112.11766), 2025-12-20, retrieved 2026-12-21T21:44:07Z): Section 5.7 cites Zhou, Chen, Zhang, Shi and He (WASA 2021, LNCS 12937, 253–262) for **1,331** without public matrices; Section 7 cites **1,326**. Gain over 1,331: **+22**.
- Dual cell `A_2(8,4;5)` equals `A_2(8,4;3)` by orthogonal duality (no separate Bayreuth Wayback capture exists for `k = 5`). The result satisfies both the full criterion and named partial win `p1` (`A_2(8,4;3) >= 1,332`).

## Not claimed

Only the lower bound `A_2(8,4;3) >= 1,353` is claimed. The unrestricted maximum remains open; as context only, an exhaustive search shows 1,353 is the maximum for unions of orbits of this order-63 cyclic group. Priority covers only the accessible sources recorded in `panel/novelty.md` (three 2026 journal articles were paywalled). No table adoption or maintainer acceptance is claimed.

## Credits

Craig Vander Galien ([CraigVG](https://github.com/CraigVG)) directed the work and takes responsibility. Prior tables, surveys and methods: Daniel Heinlein, Michael Kiermaier, Sascha Kurz and Alfred Wassermann ([arXiv:1601.02864](https://arxiv.org/abs/1601.02864)); Sascha Kurz ([arXiv:2112.11766](https://arxiv.org/abs/2112.11766)); Michael Braun, Patric R. J. Östergård and Alfred Wassermann ([Experimental Mathematics 27 (2018), 179–183](https://doi.org/10.1080/10586458.2016.1239145)); Kunxiao Zhou, Yindong Chen, Zusheng Zhang, Feng Shi and Xianmang He ([WASA 2021, LNCS 12937, 253–262](https://doi.org/10.1007/978-3-030-85928-2_20)); Axel Kohnert and Sascha Kurz ([arXiv:0807.3212](https://arxiv.org/abs/0807.3212)).

AI disclosure: OpenAI Codex found the code; Google Gemini independently re-verified the construction, ran the three fresh panel reviews, and prepared the package; Anthropic Claude orchestrated. Responsibility rests with Craig Vander Galien.

Source code is AGPL-3.0. Original text and data are CC BY 4.0 under the [project licensing terms](https://github.com/elder-plinius/V3R1T4S/blob/main/LICENSING.md).
