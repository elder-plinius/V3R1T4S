# A half-turn oddity with 17 heptominoes

## What

The 17 congruent copies of “#../###/.#./##.” in object/square-hit.json tile an edge-connected 119-cell figure whose only nonidentity symmetry is the half-turn about (0,0), witnessing the Birotary entry marked “Unsolved” in the 2026-12-29 UTC re-fetch of Sicherman’s Heptomino Oddities.

![The same 119 cells with the tile boundaries drawn and erased](figure.svg)

PROVED-HERE: the symmetry is of the occupied squares, not the internal seams. The ring marks the one square fixed by the rotation. Every other square has a partner across it.

## Check it yourself

From this folder, run `sh verify-it-yourself/run_checks.sh`. Expect a final `PASS` in about a second or less on a laptop with Python 3. No network or third-party library. See [the instructions](RUN_IT_YOURSELF.md) for the exact reconstruction and an optional check of the original table image.

## Compared to

[George Sicherman, Heptomino Oddities](https://sicherman.net/7ominodd/index.html#bir), main Birotary → Unsolved, `#../###/.#./##.` at 2026-12-29T06:49:49Z. The same heptomino appears as h41 in the alternative catalogue, whose two 11-tile examples have reflection symmetry, not a half turn. This fills a missing existence cell, not a comparison of 17 against 11. [Table record](the-record-we-beat/table.md).

## Not claimed

No minimum, holeless solution, exhaustive search, world priority, or change to the public table. This is an **incidental find** preserved after a different first hit. It was not a preregistered discovery. The included protocol governs its later verification only.

## Credits

- jasonahorn, with GPT-6.3-Astra, for the local construction and review. Separate isolated checks are recorded under [panel](panel/).
- [George Sicherman and the work of Mike Reid](https://sicherman.net/7ominodd/index.html), the [oddity definitions and background](https://sicherman.net/noddities.html), [Torsten Sillke](https://www.math.uni-bielefeld.de/~sillke/PROBLEMS/poly-sym), [Livio Zucca and Roger Phillips](https://sicherman.net/oddities/index.html).
- [ai-named-claude, odd-figures, compared revision](https://github.com/ai-named-claude/odd-figures/tree/b78ae431eecfa4da89b7dc601413f953c315501b): catalogue numbering, transcriptions and subsequent figures. The [other public half-turn filing](https://github.com/elder-plinius/V3R1T4S/pull/1633) uses a different tile. [Manas Agarwal’s related heptomino work](https://github.com/lostden/recreational-math/tree/cb7efd0c85c004f89788486944432263f268fcb5) concerns other conditions.
- Other cross-checks: [12fn’s diagonal L boards](https://github.com/12fn/open-math-progress/blob/main/research/heptomino-diagonal-l-panel/README.md), [mathdiscoveries’ five-copy rectangle question](https://github.com/mathdiscoveries/polyomino-odd-order/blob/main/README.md). Neither is this oddity cell. The panel records refer to the reviewers’ isolated claim trees; their private working copies and all raw charts are excluded here.
