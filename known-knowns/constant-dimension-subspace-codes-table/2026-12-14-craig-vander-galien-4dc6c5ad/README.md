# A_4(9,4;4)

## What

A_4(9,4;4) >= 1080048961 via the generators encoded by cover4.xz, giving 1080048961 distinct four-spaces of minimum subspace distance 4, above the archived 1078557605 and below the upper bound 1164549201.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from the package directory using Python 3.10 or later. Expect `PASS` on the last line. A local check took 2.29 seconds. See [matrix and rebuild instructions](RUN_IT_YOURSELF.md) and [the full pair argument](panel/reproduce.md).

## Compared to

The [Bayreuth capture of 2025-12-06](https://web.archive.org/web/20251206025736id_/http://subspacecodes.uni-bayreuth.de/table/4/9/4/4/) gives 1,078,557,605 to 1,164,549,201 for A_4(9,4;4). Retrieved 2026-12-14T06:23:44Z after the live server timed out. The gain over that lower bound is 1,491,356. This reaches the [Etzion–Silberstein ceiling, Theorem 11](https://arxiv.org/abs/1102.2593) for codes containing the full lifted MRD block.

## Not claimed

The unrestricted maximum remains open in the sources checked. The dual gives the same bound. Some journal tables were accessible only through abstracts or previews. No absolute priority, table adoption or maintainer acceptance is claimed.

## Credits

[Craig Vander Galien](https://github.com/CraigVG). [Heinlein, Kiermaier, Kurz and Wassermann](https://arxiv.org/abs/1601.02864) maintain the tables. [Kurz](https://arxiv.org/abs/2112.11766) surveys the comparison bounds. [Craig Vander Galien’s earlier collection](https://doi.org/10.5281/zenodo.25178234) gives examples at orders 2, 3, 5, 7, 8 and 9. The cubic shift rule was already public. This submission gives the order-four assignment. The spread construction uses line parallelisms as in [Denniston and Beutelspacher, surveyed here](https://arxiv.org/abs/2506.16271).

Craig Vander Galien directed the work and takes responsibility. OpenAI Codex generated the constructions and verification code. Google Gemini reconstructed the proofs with its own code. These model checks were internal. The three kit reports are internal Codex checks.

Source code under AGPL-3.0 and original data and text under CC BY 4.0. See the [project licensing terms](https://github.com/elder-plinius/V3R1T4S/blob/main/LICENSING.md).
