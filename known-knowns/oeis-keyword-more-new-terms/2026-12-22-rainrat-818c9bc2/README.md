# 2026-12-22-rainrat-818c9bc2: OEIS A399997 `a(18) >= 133` lower bound (`p2` partial win)

## What

The explicit 18-element subset of {0, ..., 153} in object/witness_a399997_n18_D133.json has 133 distinct positive differences (span 152), proving the lower bound a(18) >= 133 for the next unknown term of OEIS A399997 and strictly improving Ed Pegg Jr's published lower bound of 129 by +4, with no claim of equality a(18) = 133 or bounds for n >= 19.

The object is `object/witness_a399997_n18_D133.json` (`n = 18`, `m = 153`, `span = 152`, `D = 133`, sha256 `818c9bc2473568aa89c96fac43509b4fd5935c29d3d1d1579ab4e79033122c5a`):

`S = [0, 3, 4, 12, 17, 19, 37, 48, 58, 80, 86, 110, 133, 136, 137, 145, 150, 152]`

## Check it yourself

Run from this package folder:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (under a second, Python 3 standard library only). It verifies 6 published OEIS A399997 examples, 3 negative controls, and every property of `object/witness_a399997_n18_D133.json`.

## Compared to

| table | cell | table value | our value | URL | fetched (UTC) |
|---|---|---:|---:|---|---|
| OEIS A399997 (live JSON & b-file) | `a(18)` lower bound (Ed Pegg Jr comment; DATA ends at `a(17) = 117`) | 129 | 133 | https://oeis.org/search?q=id:A399997&fmt=json | 2026-12-22T18:59:58Z |
| `Verified-Superintelligence/math` (Zenodo `10.5281/zenodo.25162849`) | `a(18)` lower bound (`witness_n18_131.txt`, commit `06298bb1`) | 131 | 133 | https://github.com/Verified-Superintelligence/math | 2026-12-22T19:01:08Z |

Live OEIS checks (`A399997` JSON, `history?seq=A399997`, `b399997.txt`) confirmed `keyword:more`, DATA/b-file ending at `a(17) = 117`, revision `#30` (`2026-11-30`) with no pending draft for `a(18)`, and Ed Pegg Jr's published lower bound `a(18) >= 129`. An independent literature/code search also located `a(18) >= 131` in `Verified-Superintelligence/math` (Zenodo `10.5281/zenodo.25162849`, 2026-12-16). Our witness (`D = 133`) strictly beats both (`+4` over OEIS's `129`, `+2` over `131`), is structurally unrelated (max overlap `6/18` under translation/reflection), and beats every 1-mark extension of OEIS's `a(17) = 117` witness (`<= 125`).

## Not claimed

- Not claiming the exact equality `a(18) = 133` in this `p2` package (re-running our GPU exhaustive exclusion of `D >= 134` takes ~5–7 hours on a laptop GPU, exceeding the `<= 1 hour` skeptic rerun budget for `oeis-keyword-more-new-terms`; see `HOW_WE_FOUND_IT.md` for unpanelled exploratory context).
- Not claiming lower bounds for any other index `n >= 19` (exploratory `a(19)..a(24)` results are mentioned only as unverified context in `HOW_WE_FOUND_IT.md`).
- Not claiming uniqueness of the `D = 133` witness.

## Credits

- Wujie Gu (OEIS A399997 author), Sean A. Irvine, Ed Pegg Jr (trimmed sparse-ruler lower bounds `a(16)..a(24)`), Ruud H. G. van Tol (`a(16)..a(17)`), and Jason (Haoxuan) Dong (`a(17) = 117` integer Fourier proof): https://oeis.org/A399997.
- O. Pikhurko and T. Schoen, "Integer Sets Having the Maximum Number of Distinct Differences", *Integers* 7 (2007), #A11: https://math.colgate.edu/~integers/h11/h11.Abstract.html.
- `Verified-Superintelligence/math` (Zenodo `10.5281/zenodo.25162849`, commit `06298bb1`, 2026-12-16) for the prior external `a(18) >= 131` witness compared against here: https://github.com/Verified-Superintelligence/math.
- Contributed by RainRat using the V3R1T4S `oeis-keyword-more-new-terms` target.
