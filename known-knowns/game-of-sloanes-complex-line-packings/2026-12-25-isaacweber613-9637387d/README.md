# Game of Sloanes: 48 lines in C^5 with coherence 0.5337573703

## What

The 48 vectors in C^5 in `object/5x48_zthr.txt` (sha256 9637387d9fc12cb40dd560796bba4955fe2867614298df5d5545cbf01c6beadc), read in the repository's file format and normalised, have coherence 0.53375737029660710053... at 40-digit mpmath precision, which is lower by 0.00721402970339... than the Best Coherence 0.54097140 listed for the row (5, 48), not marked provably optimal and with lower bound 0.50578054, in the live Game of Sloanes README table as fetched on 2026-12-23 at 16:17:56 UTC (sha256 699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d).

It is also 0.0009479 below the best other public file we found for this cell, `5x48_krf.txt` (0.5347052349736).
Status: full success criterion (a main-grid row), confirmed by a three-reviewer panel (`panel/`).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (about a second on a laptop, Python 3 standard library only).

## Compared to

- Live table, row (5, 48): Best Coherence `0.54097140`, lower bound `0.50578054`, creator hlc, no optimality mark;
  <https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md>, fetched 2026-12-23T16:35:47Z, HTTP 200.
- Best other public file: `5x48_krf.txt`, upstream pull request #30, open, `0.5347052349736`.
- Other public files, all higher: see `the-record-we-beat/README.md`.

## Not claimed

- Not claimed optimal, nor a global minimum. A longer search may find a lower value.
- The 48 lines are 16 orbits of a cyclic group of order 3 only up to an angle with sine about 5e-4 in the saved coordinates, because
  the last polishing step moved all vectors freely.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>). The table's (5, 48) packing is credited there to "hlc".
- Earlier improvements of this cell: pull requests
  <https://github.com/gnikylime/GameofSloanes/pull/30>, <https://github.com/gnikylime/GameofSloanes/pull/19>,
  <https://github.com/gnikylime/GameofSloanes/pull/14>, <https://github.com/gnikylime/GameofSloanes/pull/17>, and
  <https://github.com/inSeas0n/complex-projective-frontier>.
- The idea of trying symmetric packings came from RyanFDing's symmetric 6x48 packing
  (<https://github.com/gnikylime/GameofSloanes/pull/31>).
- Contributor: isaacweber613, with an AI agent (Claude) running the search and the checks.
