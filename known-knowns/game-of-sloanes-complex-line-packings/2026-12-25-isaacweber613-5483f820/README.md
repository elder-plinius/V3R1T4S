# Game of Sloanes: 18 lines in C^7 with coherence 0.3040860755

## What

The 18 vectors in C^7 stored in object/7x18_zthr.txt (sha256 5483f820462ae6524daee9ba8dbae100e272d408e996f70c2d587e571208f9b5), after normalisation, have coherence 0.304086075497503... (mpmath, 40 digits), which is at least the listed lower bound 0.30403450 and lower by 0.0000842845 than the Best Coherence 0.30417036 listed for the row (7, 18), not marked provably optimal, in the Game of Sloanes README table as fetched on 2026-12-23T16:52:38Z.

It is also 0.0000066 below the best other public file we found for this cell, `7x18_kfr.txt` (0.3040927083726).
Status: full success criterion (a main-grid row), confirmed by a three-reviewer panel (`panel/`).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (about a second on a laptop, Python 3 standard library only).

## Compared to

- Live table, row (7, 18): Best Coherence `0.30417036`, lower bound `0.30403450`, creator hlc, no optimality mark;
  <https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md>, fetched 2026-12-23T16:35:47Z, HTTP 200.
- Best other public file: `7x18_kfr.txt`, upstream pull request #24, open, `0.3040927083726`.
- Other public files, all higher: see `the-record-we-beat/README.md`.

## Not claimed

- Not claimed optimal, nor a global minimum. A longer search may find a lower value.
- The 18 lines are 6 orbits of a cyclic group of order 3 only up to an angle with sine about 2e-5 in the saved coordinates, because
  the last polishing step moved all vectors freely.
- The gain over the best public file is small (6.6e-6). All 153 overlaps agree to within 1e-8, but the lower bound is not reached.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>). The table's (7, 18) packing is credited there to "hlc".
- Earlier improvements of this cell: pull requests
  <https://github.com/gnikylime/GameofSloanes/pull/24>,
  <https://github.com/gnikylime/GameofSloanes/pull/16>,
  <https://github.com/gnikylime/GameofSloanes/pull/20>,
  and <https://github.com/inSeas0n/complex-projective-frontier>.
- The idea of trying symmetric packings came from RyanFDing's symmetric 6x48 packing
  (<https://github.com/gnikylime/GameofSloanes/pull/31>).
- Contributor: isaacweber613, with an AI agent (Claude) running the search and the checks.
