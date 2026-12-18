# 2026-12-16-rainrat-ae10af1e: 181-knight covering of the 35x35 board

## What

An explicit saved list of 181 distinct in-range knight squares on the 35x35 board occupies or attacks all 1225 squares, strictly improving the live Contest Center record of 182 knights with no tighter 35x35 bound in the cited live OEIS listing or provided literature check.

The object is `object/knights_35x35_181.txt` (zero-based `(row, column)` coordinates, one comment line plus 181 coordinate lines; sha256 `ae10af1ee775989dccb570a4dd3299057873a1188f0969eb6350e5de8ef3dad5`).

## Check it yourself

Run from this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (under a second, Python 3 and awk only). It runs two independent exhaustive checkers and rejects a corrupted coordinate copy.

## Compared to

| table | cell | table value | our value | URL | fetched (UTC) |
|---|---|---:|---:|---|---|
| Contest Center 35x35 board page | 35x35 knight covering | 182 | 181 | https://www.contestcen.com/kn35.htm | 2026-12-16T00:17:49Z |
| OEIS A006075 | a(35) upper-bound context | exact data only through a(21)=68; comment lists 68,75,82,88,96,102,... | 181 | https://oeis.org/A006075 | 2026-12-16T00:17:46Z |

The live Contest Center 35x35 page shows a 182-knight cover and a 183-knight Monier-pattern cover; the smaller is 182. The index page `https://www.contestcen.com/knight.htm` names no newer 35x35 record. A bounded arXiv/web literature search and searches of the public `elder-plinius/V3R1T4S` repository found no newer or equal 35x35 covering.

## Not claimed

- No claim about any other board size or shape; this is one cell, the 35x35 board.
- No claim that 181 is optimal or minimal: this is a lower-bound construction (one fewer knight than the published covering), not an optimality proof.
- No claim of uniqueness or structural specialness.
- No claim that the published pattern was wrong; the new set was found by one-swap repair starting from the 182-knight published pattern.

## Credits

- Frank Rubin and The Contest Center, "Knight Coverings for Large Chessboards" and the 35x35 board page: https://www.contestcen.com/knight.htm and https://www.contestcen.com/kn35.htm (published 182-knight pattern used as seed and comparison).
- OEIS A006075, N. J. A. Sloane et al.: https://oeis.org/A006075 (sequence and upper-bound context).
- Lee Morgenstern's archived optimality work and the cited knight-domination literature (Jackson-Pargas, Lemaire, Fisher, Rubin) as recorded in the bank target; not re-verified here.
- The V3R1T4S workspace and its `knight-covering-large-boards` bank target.
