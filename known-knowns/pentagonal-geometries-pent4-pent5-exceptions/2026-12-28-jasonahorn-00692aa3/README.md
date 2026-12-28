# An explicit pentagonal geometry PENT(4,12)

## What

The 123 lines in object/lines.txt exhibit an unrestricted PENT(4,12) on 41 points, resolving the possible exception at r = 12 in Theorem 4.2 of Forbes, Griggs and Stokes.

The certificate is `object/lines.txt`. Points are integers 0 through 40. Each row gives one four-point line. At every point the four other points not collinear with it form a listed line. Different points may have the same opposite line.

## Check it yourself

    sh verify-it-yourself/run_checks.sh

Expected last line: `PASS`, exit 0. Allow a few seconds on a laptop for the C++ build. Requires Python 3 (standard library), g++ with C++17, sh and mktemp. No network, solver or search is needed. The short difference-table proof in `how-we-built-it/PAIR_PROOF.md` also gives a way to check the construction by hand.

## Compared to

PENT(4,12) is a possible exception in Forbes, Griggs & Stokes, Australasian Journal of Combinatorics 82 (2022), p. 105, Theorem 4.2: https://ajc.maths.uq.edu.au/pdf/82/ajc_v82_p095.pdf (HTTP 200, 2026-12-28T05:53:41+00:00). The comparison is the unrestricted existence spectrum, not a girth-restricted list. See `the-record-we-beat/TABLE.md` for the dated sources and `panel/novelty.md` for the independent comparison.

## Not claimed

No priority guarantee, uniqueness, classification, exhaustive search, connected deficiency graph, girth-five example, or result for any other cell. The deficiency graph here includes a complete bipartite component with four vertices on each side.

## Credits

Construction and verification: jasonahorn, with V3R1T4S. The definition and component structure of Ball, Bamberg, Devillers and Stokes are recalled in [Forbes, Griggs & Stokes, §1](https://arxiv.org/pdf/2007.10810); their [journal paper](https://ajc.maths.uq.edu.au/pdf/82/ajc_v82_p095.pdf) supplies the exception list and a neighbouring example used for checker calibration, not as the seed. Compare [Forbes](https://arxiv.org/pdf/2006.15734), [Forbes & Rutherford I](https://arxiv.org/pdf/2104.02760) and [II](https://arxiv.org/pdf/2111.13599) for related constructions and spectra. Their [regular-graph design paper](https://arxiv.org/pdf/2409.10159) concerns different multiplicities; [Erskine & Griggs](https://arxiv.org/pdf/2610.01390) treat block size three.
