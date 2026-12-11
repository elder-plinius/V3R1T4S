# Game of Sloanes: 34 lines in C^5 with coherence 0.4969525386

## What

The 34 unit vectors in C^5 of `object/5x34_lfrg.txt` (sha256 a86cf4608e18eb4a571a02b7e8099cadb36b6f3b8b7cd80e066ad38b1e0696a1), normalised, have coherence 0.4969525386302549... at 40-digit mpmath precision, which is 2.60e-4 below the Game of Sloanes table's unmarked (5, 34) Best Coherence 0.49721217 (row unchanged on a re-fetch at 2026-12-01T20:36:56Z), above its lower bound 0.46732302, given with at least 18 significant digits in the table's file format, and 2.05e-5 below the open pull request #18 packing `5x34_owhs.txt` from which it was refined.

34 unit vectors in C^5 (d = 5, n = 34) whose coherence, computed from the decimal strings of
`object/5x34_lfrg.txt` after normalising each vector (Python `decimal` at 80 significant digits), is
`mu = 0.496952538630254973...` (`0.496952538630254973637829401383` to 30 digits). The coordinates are float64 values written in decimal with at least
18 significant digits; the digits above are those of these decimal strings, not extra precision of the packing.

- The live Game of Sloanes table, the published bar, lists `0.49721217` for (5, 34) (creator jrr, not marked optimal):
  this packing is lower by 2.60e-04.
- The best public file we found for this cell (outside the table) is `5x34_lpcl.txt` by loopstudioapp (loopstudioapp/science, tag v1.0 (2026-11-28)), coherence
  `0.4969618284250`: this packing is lower by 9.29e-06, above the table's 1e-8 resolution.
- It is above the listed lower bound `0.46732302`. 249 pairs of vectors are within 1e-8 of mu.

Coordinates are given one number per line in the table's layout (real parts vector by vector, then imaginary parts).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (a few seconds on a laptop, Python 3 standard library only). See `RUN_IT_YOURSELF.md`.

## Compared to

- Live table `gnikylime/GameofSloanes` `README.md`, row (5, 34): Best Coherence `0.49721217`, lower bound
  `0.46732302`, creator jrr, no optimality mark; fetched 2026-12-01T20:08:52Z, HTTP 200, sha256
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (`the-record-we-beat/live_table_snapshot.txt`).
- Best value public on 2026-12-01: `5x34_lpcl.txt` by loopstudioapp, loopstudioapp/science, tag v1.0 (2026-11-28), coherence `0.4969618284250`,
  <https://raw.githubusercontent.com/loopstudioapp/science/a9b986c5/results/004-complex-line-packings/packings/5x34_lpcl.txt> (sha256 `f2f5fa0cfea655fb18fc086c7657482750b5966f25228b5a4d8a258a16f0b5b5`). Not copied here.
- Starting file (not the best public one): `5x34_owhs.txt` by owhs, pull request #18 of gnikylime/GameofSloanes, open, coherence `0.4969730491573`,
  <https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/5x34_owhs.txt> (sha256 `2442069e5850fc571844744530d6f459d2a69bf8a26fddbf87e50fbd234ccd91`). Not copied here.
- Other public files for this cell, none lower: `5x34.txt` (V3R1T4S #1147), `5x34_jrr.txt` (table) (values and sources in
  `the-record-we-beat/README.md`).
- The same packing is also proposed to the table by the same contributor in gnikylime/GameofSloanes pull
  request #22 (draft, opened 2026-12-01); it is this object, not prior art.
- Open and closed pull requests of elder-plinius/V3R1T4S whose title names game-of-sloanes (34, read on 2026-12-01):
  none claims a (5, 34) packing lower than `5x34_lpcl.txt`; no merged result here covers (5, 34).
- The `lpcl` files of loopstudioapp/science (tag v1.0, 2026-11-28) were also checked: `5x34_lpcl.txt` is the best public (5, 34) file, listed above.

## Not claimed

- Not claimed optimal, nor a global minimum.
- It is a refinement of a public packing: it was found by perturbing and re-polishing `5x34_owhs.txt` (by owhs),
  repeatedly from the best point found. It builds directly on that file.
- The search ran on a separate server; the chain of intermediate points is not included and the package does not
  rebuild the object. The claim rests on the object file and the checker only.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>); the table's (5, 34) record by its creator code jrr.
- The starting packing `5x34_owhs.txt`: owhs (pull request #18 of gnikylime/GameofSloanes, open).
- Contributor: lefrager-lab.
