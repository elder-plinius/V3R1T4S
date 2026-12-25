# Game of Sloanes: 80 lines in C^16 with coherence 0.2342346774

## What

The 80 vectors in C^16 given by object/16x80_zsix.txt (sha256 bbe8ccd326630329866c67dec739bbaebb0db37f32541df8b4049844c2a81dbf) have, after normalisation, coherence 0.23423467743336696774 (mpmath, 40 digits), which is lower by 0.00039428 than the Best Coherence 0.23462896 listed for the sporadic, not-marked-optimal row (16, 80) in the Game of Sloanes README as fetched on 2026-12-23T15:46:18Z, and this is partial win p1 (first branch) only: not the full criterion, not an optimality claim, and not a claim about packings published elsewhere.

It is also 0.0003910 below the best other public file we found for this cell, `16x80_kfkr.txt` (0.2346256775), and 0.000365
below what a reviewer reached by polishing that file.
Status: partial win p1 (a sporadic row outside the main grid), confirmed by a three-reviewer panel (`panel/`).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (about a second on a laptop, Python 3 standard library only).

## Compared to

- Live table, row (16, 80): Best Coherence `0.23462896`, lower bound `0.22501758`, creator jrr, no optimality mark;
  <https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md>, fetched 2026-12-23T15:57:37Z, HTTP 200.
- Best other public file: `16x80_kfkr.txt`, upstream pull request #21 (open), `0.2346256774859`.
- Other public files, all higher: see `the-record-we-beat/README.md`.

## Not claimed

- Not claimed optimal, nor a global minimum. A longer search may find a lower value.
- Not the bank's full criterion, which needs d <= 7. This is partial win p1.
- The 80 lines are 5 orbits of a cyclic group of order 16 only up to an angle with sine about 4e-6, because the last
  polishing step moved all vectors freely.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>). The table's (16, 80) packing: Juan Roman-Roche and Sebastian Roca-Jerat (jrr).
- Earlier improvements of this cell: Kairui Feng (<https://github.com/gnikylime/GameofSloanes/pull/21>) and TheBenMeadows
  (<https://github.com/gnikylime/GameofSloanes/pull/20>).
- The idea of trying symmetric packings came from RyanFDing's symmetric 6x48 packing
  (<https://github.com/gnikylime/GameofSloanes/pull/31>).
- Contributor: isaacweber613, with an AI agent (Claude) running the search and the checks.
