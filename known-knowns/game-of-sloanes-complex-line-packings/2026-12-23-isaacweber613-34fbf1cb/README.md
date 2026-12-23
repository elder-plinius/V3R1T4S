# Game of Sloanes: 17 lines in C^7 with coherence 0.2988217097

## What

The 17 vectors in C^7 stored in object/7x17_zthr.txt (sha256 34fbf1cbe79e8b292c4493d39199fbeca656419c3072cd62667b455342d19b82), read in the Game of Sloanes file layout and normalised, have coherence 0.29882170965050841... (mpmath, 40 digits), which is lower by 0.0000181803... than the Best Coherence 0.29883989 listed for the row (7,17), not marked provably optimal, in the live README table fetched 2026-12-23T17:24:34Z, and is above that row's listed lower bound 0.29880715.

It is also 0.0000066 below the best other public file we found for this cell, `7x17_kfr.txt` (0.2988283371375).
Status: full success criterion (a main-grid row), confirmed by a three-reviewer panel (`panel/`).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (about a second on a laptop, Python 3 standard library only).

## Compared to

- Live table, row (7, 17): Best Coherence `0.29883989`, lower bound `0.29880715`, creator jrr, no optimality mark;
  <https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md>, fetched 2026-12-23T17:23:57Z, HTTP 200.
- Best other public file: `7x17_kfr.txt`, upstream pull request #24, open, `0.2988283371375`.
- Other public files, all higher: see `the-record-we-beat/README.md`.

## Not claimed

- Not claimed optimal, nor a global minimum. A longer search may find a lower value.
- The gain over the best public file is small (6.6e-6). All 136 overlaps agree to within 1e-8, but the lower bound is not reached, so this is
  not an equiangular tight frame.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>). The table's (7, 17) packing: Juan Roman-Roche and Sebastian Roca-Jerat (jrr).
- Earlier improvements of this cell: Kairui Feng (<https://github.com/gnikylime/GameofSloanes/pull/24>), pull requests
  <https://github.com/gnikylime/GameofSloanes/pull/1>, <https://github.com/gnikylime/GameofSloanes/pull/3> and <https://github.com/gnikylime/GameofSloanes/pull/5>, and
  <https://github.com/inSeas0n/complex-projective-frontier>.
- Contributor: isaacweber613, with an AI agent (Claude) running the search and the checks.
