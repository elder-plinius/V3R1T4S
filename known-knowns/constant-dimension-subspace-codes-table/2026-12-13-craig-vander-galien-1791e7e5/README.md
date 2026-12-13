# A_9(7,4;3)

## What

The 43,115,393 distinct three-dimensional subspaces of GF(9)^7 specified by `hk9.json` have minimum subspace distance four and exceed the archived Bayreuth lower bound of 43,112,403 by 2,990.

## Check it yourself

Run `sh verify-it-yourself/run_checks.sh` from this directory with Python 3.10 or later. The last line is `PASS`. A local run took 0.64 seconds. [Rebuild instructions](RUN_IT_YOURSELF.md) and [checker output](verify-it-yourself/RECEIPTS.md) are included.

## Compared to

The [Bayreuth capture of 2026-02-16](https://web.archive.org/web/20260216055648id_/http://subspacecodes.uni-bayreuth.de/table/9/7/4/3/) gives 43,112,403 to 43,644,583 for A_9(7,4;3). It was retrieved at 2026-12-13T22:10:32Z. The live server timed out, so the comparison uses the latest capture located for the cell, as the bank permits. [Kurz, equation (7.2)](https://arxiv.org/pdf/2112.11766#page=82) also gives 43,112,403. The increase over that lower bound is 2,990 planes.

[Zenodo v1.3](https://doi.org/10.5281/zenodo.25167942) contains this identical witness. The novelty report records the archive check and review timing. The result is submitted once for this cell.

## Not claimed

The unrestricted maximum remains open in the sources checked. No separate result is claimed for the dual cell, and no live listing, acceptance by the table maintainers or gain over the deposited witness is asserted.

## Credits

Craig Vander Galien ([CraigVG](https://github.com/CraigVG)), [research collection](https://doi.org/10.5281/zenodo.25161089).

The construction extends [Thomas Honold and Michael Kiermaier, Sections 5 and 6](https://arxiv.org/abs/1504.06688). [Daniel Heinlein, Michael Kiermaier, Sascha Kurz and Alfred Wassermann](https://arxiv.org/abs/1601.02864) maintain the subspace tables. [Sascha Kurz](https://arxiv.org/abs/2112.11766) gives the comparison formula. OpenAI Codex produced the construction under Craig’s direction. The collection credits Google Gemini and Anthropic Claude for internal checks. The three reports in this submission are from fresh Codex contexts.

AI-assisted construction and verification. Source code under AGPL-3.0 and original data and text under CC BY 4.0. See [the project licensing terms](../../../LICENSING.md).
