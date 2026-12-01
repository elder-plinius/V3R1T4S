# Game of Sloanes: 42 lines in C^4 with coherence 0.6240956397

## What

The 42 unit vectors in C^4 of `object/4x42_lfrg.txt`, normalised from their decimal strings, have coherence 0.62409563966086835... (exact rational evaluation), which is 6.48e-5 below the Best Coherence 0.62416041 of the live Game of Sloanes table row (4, 42) (re-read 2026-12-01, not marked optimal, lower bound 0.58038100) and 4.16e-5 below the open pull request #18 file `4x42_owhs.txt` it was refined from, with no claim of optimality.

42 unit vectors in C^4 (d = 4, n = 42) whose coherence, computed from the decimal strings of
`object/4x42_lfrg.txt` after normalising each vector (Python `decimal` at 80 significant digits), is
`mu = 0.624095639660868351...` (`0.624095639660868351113247406963` to 30 digits). The coordinates are float64 values written in decimal with at least
18 significant digits; the digits above are those of these decimal strings, not extra precision of the packing.

- The live Game of Sloanes table lists `0.62416041` for (4, 42) (creator hlc, not marked optimal):
  this packing is lower by 6.48e-05.
- The best published packing we found for this cell is `4x42_owhs.txt` by owhs (pull request #18 of gnikylime/GameofSloanes, open), coherence
  `0.6241372717196`: this packing is lower by 4.16e-05, above the table's 1e-8 resolution.
- It is above the listed lower bound `0.58038100`. 231 pairs of vectors are within 1e-8 of mu.

Coordinates are given one number per line in the table's layout (real parts vector by vector, then imaginary parts).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (a few seconds on a laptop, Python 3 standard library only). See `RUN_IT_YOURSELF.md`.

## Compared to

- Live table `gnikylime/GameofSloanes` `README.md`, row (4, 42): Best Coherence `0.62416041`, lower bound
  `0.58038100`, creator hlc, no optimality mark; fetched 2026-12-01T20:08:52Z, HTTP 200, sha256
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (`the-record-we-beat/live_table_snapshot.txt`).
- Best value public on 2026-12-01: `4x42_owhs.txt` by owhs, pull request #18 of gnikylime/GameofSloanes, open, coherence `0.6241372717196`,
  <https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x42_owhs.txt> (sha256 `826a677d7fe7d0f64a487c445551734807ce7529a282c1bad831ef092bb2f934`). Not copied here.
- Other published files for this cell, all higher: `4x42_bmea.txt`, `4x42_hlc.txt` (values and sources in
  `the-record-we-beat/README.md`).
- Open and closed pull requests of elder-plinius/V3R1T4S whose title names game-of-sloanes (34, read on 2026-12-01): none
  adds a (4, 42) packing as its claim; no merged result here covers (4, 42).

## Not claimed

- Not claimed optimal, nor a global minimum.
- It is a refinement of a published packing: it was found by perturbing and re-polishing `4x42_owhs.txt` (by owhs),
  repeatedly from the best point found. It builds directly on that file.
- The search ran on a separate server; the chain of intermediate points is not included and the package does not
  rebuild the object. The claim rests on the object file and the checker only.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>); the table's (4, 42) record by its creator code hlc.
- The starting packing `4x42_owhs.txt`: owhs (pull request #18 of gnikylime/GameofSloanes, open).
- Contributor: lefrager-lab.
