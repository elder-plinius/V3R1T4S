# Game of Sloanes: 16 lines in C^7 with coherence 0.2927724918

## What

The 16 vectors in C^7 stored in `object/7x16_zthr.txt` (sha256 18159966b742d9983b755987a1853996817fc01e75a77238b86fe7cb094887fc), read in the table's layout and normalised, have coherence 0.292772491790952..., which is lower by about 9.568e-6 than the Best Coherence 0.29278206 listed for row (7, 16), not marked provably optimal, in the live Game of Sloanes README fetched 2026-12-23T17:49:17Z, and is above that row's listed lower bound 0.29277002.

It is also 0.00000012 below the best other public file we found for this cell, `7x16_owhs.txt` (0.2927726127172).
Status: full success criterion (a main-grid row), confirmed by a three-reviewer panel (`panel/`).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (about a second on a laptop, Python 3 standard library only).

## Compared to

- Live table, row (7, 16): Best Coherence `0.29278206`, lower bound `0.29277002`, creator jrr, no optimality mark;
  <https://raw.githubusercontent.com/gnikylime/GameofSloanes/master/README.md>, fetched 2026-12-23T17:48:38Z, HTTP 200.
- Best other public file: `7x16_owhs.txt`, upstream pull request #18, open, `0.2927726127172`.
- Other public files, all higher: see `the-record-we-beat/README.md`.

## Not claimed

- Not claimed optimal, nor a global minimum. A longer search may find a lower value.
- The gain over the best public file is very small (1.2e-7). All 120 overlaps agree to within 1e-8, but the lower bound is not reached, so this
  is not an equiangular tight frame.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>). The table's (7, 16) packing: Juan Roman-Roche and Sebastian Roca-Jerat (jrr).
- Earlier improvements of this cell: the owner of pull request <https://github.com/gnikylime/GameofSloanes/pull/18>
  (7x16_owhs.txt), whose packing showed us that a symmetry of order 3 suits this cell; <https://github.com/gnikylime/GameofSloanes/pull/14>;
  <https://github.com/gnikylime/GameofSloanes/pull/1>; and
  <https://github.com/inSeas0n/complex-projective-frontier>.
- Contributor: isaacweber613, with an AI agent (Claude) running the search and the checks.
