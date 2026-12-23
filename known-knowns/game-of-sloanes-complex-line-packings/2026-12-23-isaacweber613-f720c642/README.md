# Game of Sloanes: 22 lines in C^7 with coherence 0.3210487025

## What

The 22 vectors in C^7 stored in `object/7x22_zthr.txt` (sha256 f720c6422ac93a3b1ef93c6e97f5a9d5f3a7055b3f53357027773838c20f831b), read in the Game of Sloanes file layout and normalised, have coherence 0.3210487025303190... (mpmath, 40 digits), which is lower by 0.000679357... than the Best Coherence 0.32172806 listed for the row (7, 22), not marked provably optimal, in the README table fetched 2026-12-23T16:37:40Z; optimality is not shown.

It is also 0.0001984 below the best other public file we found for this cell, `7x22_kfr.txt` (0.3212470867304).
Status: full success criterion (a main-grid row), confirmed by a three-reviewer panel (`panel/`).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (about a second on a laptop, Python 3 standard library only).

## Compared to

- Live table, row (7, 22): Best Coherence `0.32172806`, lower bound `0.31943828`, creator hlc, no optimality mark;
  <https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md>, fetched 2026-12-23T16:35:47Z, HTTP 200.
- Best other public file: `7x22_kfr.txt`, upstream pull request #24, open, `0.3212470867304`.
- Other public files, all higher: see `the-record-we-beat/README.md`.

## Not claimed

- Not claimed optimal, nor a global minimum. A longer search may find a lower value.
- The 22 lines are 7 orbits and one fixed line of a cyclic group of order 3 only up to an angle with sine about 7e-5 in the saved
  coordinates, because the last polishing step moved all vectors freely.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>). The table's (7, 22) packing is credited there to "hlc".
- Earlier improvements of this cell: pull requests
  <https://github.com/gnikylime/GameofSloanes/pull/24>,
  <https://github.com/gnikylime/GameofSloanes/pull/18>,
  <https://github.com/gnikylime/GameofSloanes/pull/20>.
- The idea of trying symmetric packings came from RyanFDing's symmetric 6x48 packing
  (<https://github.com/gnikylime/GameofSloanes/pull/31>).
- Contributor: isaacweber613, with an AI agent (Claude) running the search and the checks.
