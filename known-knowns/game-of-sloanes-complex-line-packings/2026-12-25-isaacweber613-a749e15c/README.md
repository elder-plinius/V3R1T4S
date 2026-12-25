# Game of Sloanes: 21 lines in C^7 with coherence 0.3170170897

## What

The 21 vectors in C^7 of `object/7x21_zthr.txt` (sha256 a749e15c81f4f49da946f58b11408da85a55f438e93db27f107a9b55dba30aaa), after normalisation, have coherence 0.31701708969000880..., which is more than 0.000277 below the Best Coherence 0.31729487 listed for (d,n) = (7,21) in the Game of Sloanes README table fetched 2026-12-23T16:37:59Z, a row with an empty Notes column, and is above its listed lower bound 0.31622777; no optimality is shown.

It is also 0.0001170 below the best other public file we found for this cell, `7x21_jde.txt` (0.3171340768549).
Status: full success criterion (a main-grid row), confirmed by a three-reviewer panel (`panel/`).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (about a second on a laptop, Python 3 standard library only).

## Compared to

- Live table, row (7, 21): Best Coherence `0.31729487`, lower bound `0.31622777`, creator hlc, no optimality mark;
  <https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md>, fetched 2026-12-23T16:35:47Z, HTTP 200.
- Best other public file: `7x21_jde.txt`, upstream pull request #32, open; also in inSeas0n/complex-projective-frontier, `0.3171340768549`.
- Other public files, all higher: see `the-record-we-beat/README.md`.

## Not claimed

- Not claimed optimal, nor a global minimum. A longer search may find a lower value.
- The 21 lines are 7 orbits of a cyclic group of order 3 only up to an angle with sine about 8e-5 in the saved coordinates, because
  the last polishing step moved all vectors freely.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>). The table's (7, 21) packing is credited there to "hlc".
- Earlier improvements of this cell: pull requests
  <https://github.com/gnikylime/GameofSloanes/pull/32>,
  <https://github.com/gnikylime/GameofSloanes/pull/24>,
  and <https://github.com/RyanFDing/math-bounds-2026>.
- The idea of trying symmetric packings came from RyanFDing's symmetric 6x48 packing
  (<https://github.com/gnikylime/GameofSloanes/pull/31>).
- Contributor: isaacweber613, with an AI agent (Claude) running the search and the checks.
