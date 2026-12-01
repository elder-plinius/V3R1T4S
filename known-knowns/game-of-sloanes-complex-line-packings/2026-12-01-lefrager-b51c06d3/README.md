# Game of Sloanes: 31 lines in C^7 with coherence 0.3485089689

## What

The 31 unit vectors in C^7 of `claim/object/7x31_lfrg.txt` (sha256 b51c06d3298108c944b05b6dde573fa1225d8b9ecac52e909647f3b6de9fac8f), written to at least 17 significant digits in the Game of Sloanes file format, have coherence 0.3485089688514222..., computed exactly from the file's decimal strings after normalisation; this is 9.07e-4 below the live table's Best Coherence 0.34941560 for the (7, 31) row (not marked optimal; fetched 2026-12-01T20:36:44Z), above that row's lower bound 0.33806170, and 3.45e-7 below the starting packing `7x31_bmea.txt` (sha256 accf82a6ee2089b168a50f6100f78a3b3a7edf28ca8af3bf01ed8e0386c01d5c).

31 unit vectors in C^7 (d = 7, n = 31) whose coherence, computed from the decimal strings of
`object/7x31_lfrg.txt` after normalising each vector (Python `decimal` at 80 significant digits), is
`mu = 0.348508968851422212...` (`0.348508968851422212342135746680` to 30 digits). The coordinates are float64 values written in decimal with at least
17 significant digits; the digits above are those of these decimal strings, not extra precision of the packing.

- The live Game of Sloanes table lists `0.34941560` for (7, 31) (creator jrr, not marked optimal):
  this packing is lower by 9.07e-04.
- The best published packing we found for this cell is `7x31_bmea.txt` by bmea (GitHub TheBenMeadows) (object of pull request #1184 of elder-plinius/V3R1T4S, open), coherence
  `0.3485093138522`: this packing is lower by 3.45e-07, above the table's 1e-8 resolution.
- It is above the listed lower bound `0.33806170`. 325 pairs of vectors are within 1e-8 of mu.

Coordinates are given one number per line in the table's layout (real parts vector by vector, then imaginary parts).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (a few seconds on a laptop, Python 3 standard library only). See `RUN_IT_YOURSELF.md`.

## Compared to

- Live table `gnikylime/GameofSloanes` `README.md`, row (7, 31): Best Coherence `0.34941560`, lower bound
  `0.33806170`, creator jrr, no optimality mark; fetched 2026-12-01T20:08:52Z, HTTP 200, sha256
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (`the-record-we-beat/live_table_snapshot.txt`).
- Best value public on 2026-12-01: `7x31_bmea.txt` by bmea (GitHub TheBenMeadows), object of pull request #1184 of elder-plinius/V3R1T4S, open, coherence `0.3485093138522`,
  <https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/564cd557fba08db53e588d65ce1e5635e82fce0a/known-knowns/game-of-sloanes-complex-line-packings/2026-11-19-benjamin-meadows-accf82a6/object/7x31_bmea.txt> (sha256 `accf82a6ee2089b168a50f6100f78a3b3a7edf28ca8af3bf01ed8e0386c01d5c`). Not copied here.
- Other published files for this cell, none lower: `7x31_owhs.txt` (GoS #18), `7x31_jrr.txt` (table), `7x31.txt` (V3R1T4S #1149) (values and sources in
  `the-record-we-beat/README.md`).
- The same packing is also proposed to the table by the same contributor in gnikylime/GameofSloanes pull
  request #22 (draft, opened 2026-12-01); it is this object, not prior art.
- Open and closed pull requests of elder-plinius/V3R1T4S whose title names game-of-sloanes (34, read on 2026-12-01):
  none claims a (7, 31) packing lower than `7x31_bmea.txt`; no merged result here covers (7, 31).

## Not claimed

- Not claimed optimal, nor a global minimum.
- It is a refinement of a published packing: it was found by perturbing and re-polishing `7x31_bmea.txt` (by bmea (GitHub TheBenMeadows)),
  repeatedly from the best point found. It builds directly on that file.
- The search ran on a separate server; the chain of intermediate points is not included and the package does not
  rebuild the object. The claim rests on the object file and the checker only.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>); the table's (7, 31) record by its creator code jrr.
- The starting packing `7x31_bmea.txt`: bmea (GitHub TheBenMeadows) (object of pull request #1184 of elder-plinius/V3R1T4S, open).
- Contributor: lefrager-lab.
