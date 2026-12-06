# Game of Sloanes: 25 lines in C^4 with coherence 0.5664639832

## What

The 25 vectors of `object/4x25_lfrg.txt` (float64 coordinates, normalised) have coherence 0.5664639832040051, computed with mpmath (40-digit working precision) from the file's decimal strings, which is 2.91e-05 below the live Game of Sloanes Best Coherence 0.56649311 for (4, 25) (table re-read 2026-12-01T20:36:50Z, row not marked optimal, above the lower bound 0.53452248) and 1.19e-06 below the open-pull-request packing `4x25_owhs.txt` by owhs from which it was refined; no optimality is shown.

25 unit vectors in C^4 (d = 4, n = 25) whose coherence, computed from the decimal strings of
`object/4x25_lfrg.txt` after normalising each vector (Python `decimal` at 80 significant digits), is
`mu = 0.566463983204005118...` (`0.566463983204005118017303220142` to 30 digits). The coordinates are float64 values written in decimal with at least
18 significant digits; the digits above are those of these decimal strings, not extra precision of the packing.

- The live Game of Sloanes table lists `0.56649311` for (4, 25) (creator hlc, not marked optimal):
  this packing is lower by 2.91e-05.
- The best published packing we found for this cell is `4x25_owhs.txt` by owhs (pull request #18 of gnikylime/GameofSloanes, open), coherence
  `0.5664651690936`: this packing is lower by 1.19e-06, above the table's 1e-8 resolution.
- It is above the listed lower bound `0.53452248`. 136 pairs of vectors are within 1e-8 of mu.

Coordinates are given one number per line in the table's layout (real parts vector by vector, then imaginary parts).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (a few seconds on a laptop, Python 3 standard library only). See `RUN_IT_YOURSELF.md`.

## Compared to

- Live table `gnikylime/GameofSloanes` `README.md`, row (4, 25): Best Coherence `0.56649311`, lower bound
  `0.53452248`, creator hlc, no optimality mark; fetched 2026-12-01T20:08:52Z, HTTP 200, sha256
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (`the-record-we-beat/live_table_snapshot.txt`).
- Best value public on 2026-12-01: `4x25_owhs.txt` by owhs, pull request #18 of gnikylime/GameofSloanes, open, coherence `0.5664651690936`,
  <https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x25_owhs.txt> (sha256 `2ffe8273ecfcffb57e667e1112e8c8b73afc0e0c1c5afe6fe1b32690bc2ad7ab`). Not copied here.
- Other published files for this cell, none lower: `4x25_hlc.txt` (table) (values and sources in
  `the-record-we-beat/README.md`).
- The same packing is also proposed to the table by the same contributor in gnikylime/GameofSloanes pull
  request #22 (draft, opened 2026-12-01); it is this object, not prior art.
- Open and closed pull requests of elder-plinius/V3R1T4S whose title names game-of-sloanes (34, read on 2026-12-01):
  none claims a (4, 25) packing lower than `4x25_owhs.txt`; no merged result here covers (4, 25).
- The `lpcl` files of loopstudioapp/science (tag v1.0, 2026-11-28) were also checked: there is no (4, 25) file among them.

## Not claimed

- Not claimed optimal, nor a global minimum.
- It is a refinement of a published packing: it was found by perturbing and re-polishing `4x25_owhs.txt` (by owhs),
  repeatedly from the best point found. It builds directly on that file.
- The search ran on a separate server; the chain of intermediate points is not included and the package does not
  rebuild the object. The claim rests on the object file and the checker only.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>); the table's (4, 25) record by its creator code hlc.
- The starting packing `4x25_owhs.txt`: owhs (pull request #18 of gnikylime/GameofSloanes, open).
- Contributor: lefrager-lab.
