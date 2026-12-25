# Game of Sloanes: 64 lines in C^4 with coherence 0.6847324523

## What

The 64 vectors in C^4 in object/4x64_v3z4.txt (sha256 fcd0b42a21c92d3456c3788a6a7c6fe39e40baaceb126a65e1ca2c2a5f2c03a9), normalised, have coherence 0.68473245234741..., which is 0.00242774... below the Best Coherence 0.68716020 listed for the sporadic, not-marked-optimal row (4, 64) of the Game of Sloanes README table as fetched 2026-12-23T15:13:22Z, and this is partial win p1 (first alternative), not an optimality result.

It is also 0.0011127 below the best other public file we found for this cell, `4x64_ARC.txt` (0.6858451926653).
Status: partial win p1 (a sporadic row outside the n <= 49 grid), confirmed by a three-reviewer panel (`panel/`).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (about a second on a laptop, Python 3 standard library only).

## Compared to

- Live table, row (4, 64): Best Coherence `0.68716020`, lower bound `0.60000000`, creator hlc, no optimality mark;
  <https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md>, fetched 2026-12-23T15:12:00Z, HTTP 200.
- Best other public file: `4x64_ARC.txt`, upstream pull request #19 (open), `0.6858451926653`.
- Other public files, all higher: see `the-record-we-beat/README.md`.

## Not claimed

- Not claimed optimal, nor a global minimum. The search finds many packings close to this value, so a lower one may exist.
- Not the bank's full criterion for the main grid: the row is sporadic, so this is partial win p1.
- The packing came from a search among unions of 16 orbits of diag(1, i, -1, -i). The last polishing step ran without
  that symmetry, so in the saved coordinates the symmetry holds only to about 5e-4 (`panel/reproduce.md`).
- The table asks for a letters-only creator string in file names; the file would need a new name before any submission there.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>). The table's (4, 64) packing: Henry Cohn (hlc).
- Earlier improvements of this cell: tretoef-estrella (<https://github.com/gnikylime/GameofSloanes/pull/11>),
  arhancanli (<https://github.com/gnikylime/GameofSloanes/pull/19>), TheBenMeadows
  (<https://github.com/gnikylime/GameofSloanes/pull/20>).
- The idea of trying symmetric packings came from RyanFDing's symmetric 6x48 packing
  (<https://github.com/gnikylime/GameofSloanes/pull/31>).
- Contributor: isaacweber613, with an AI agent (Claude) running the search and the checks.
