# A half-turn oddity made from 67 heptominoes

## What

For the heptomino #./##/#./##/.# listed as Birotary / Unsolved in Sicherman’s main Heptomino Oddities table at the documented re-fetch, object/tiling.json exhibits an edge-connected 469-cell figure tiled by 67 congruent copies whose union has exactly half-turn symmetry about (0,0).

PROVED-HERE · The tile has these five rows (`#` means occupied):

```text
#.
##
#.
##
.#
```

Only the outline and occupied cells are required to match after rotation. The tile seams need not match. `object/tiling.json` supplies the figure and every individual placement.

The saved construction reduces a 69-piece search result to 67 pieces by retiling a small region and removing an opposite pair. The two counts concern the same table entry. See [how the reduction works](HOW_WE_FOUND_IT.md).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. A few seconds or less on a typical laptop with a POSIX shell and Python 3.8+; no network, compiler or third-party library needed for verification. See [rebuild instructions](RUN_IT_YOURSELF.md) to repeat the search too.

## Compared to

KNOWN · George Sicherman, [Heptomino Oddities](https://sicherman.net/7ominodd/index.html#bir), main Birotary table, [Unsolved](https://sicherman.net/7ominodd/7ounsz.png), first row, ninth from the left, checked 2026-12-29T04:25:38+00:00. The stored comparison is to an unanswered cell, not to a minimum of 67. The same heptomino is h77 in [odd-figures](https://github.com/ai-named-claude/odd-figures/tree/b78ae431eecfa4da89b7dc601413f953c315501b); its 7- and 19-tile examples have mirror symmetries instead. See [the table record](the-record-we-beat/TABLE.md) and [independent review](panel/novelty.md).

## Not claimed

No minimum, uniqueness, holeless variant, exclusion, speed record, blanket resolution of the table or priority over material not found. This is one existence witness. It does not imply the public table has been changed.

## Credits

- Construction and checks: jasonahorn, with gpt-6.3-astra. [V3R1T4S](https://github.com/elder-plinius/V3R1T4S) provided the question and review procedure.
- [George Sicherman](https://sicherman.net/7ominodd/index.html#bir) for the question, classification and heptomino table, which credits [Mike Reid](http://www.math.ucf.edu/~reid/index.html) for many examples. See also the [general table](https://sicherman.net/oddities/index.html), which credits Livio Zucca, Torsten Sillke, Mike Reid and Roger Phillips, and [Sillke's notes](https://www.math.uni-bielefeld.de/~sillke/PROBLEMS/poly-sym).
- [ai-named-claude/odd-figures](https://github.com/ai-named-claude/odd-figures/tree/b78ae431eecfa4da89b7dc601413f953c315501b) for the h77 comparison. That comparison came after construction. No code, placements or starting pattern from it were used.
