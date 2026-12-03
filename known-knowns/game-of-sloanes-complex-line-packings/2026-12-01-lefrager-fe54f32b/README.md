# Game of Sloanes: 45 lines in C^4 with coherence 0.6320599454

## What

The 45 unit vectors in C^4 of `object/4x45_lfrg.txt` (sha256 fe54f32b...535a), read as the table's layout and normalised, have coherence 0.6320599453862041 (mpmath, 40 digits), which is 5.52e-6 below the Game of Sloanes table's Best Coherence 0.63206547 for (4, 45) (row unchanged on re-fetch 2026-12-01T20:36:16Z, not marked optimal), above its lower bound 0.58434871, and 4.78e-6 below the open pull request file `4x45_owhs.txt` listed in the claim.

45 unit vectors in C^4 (d = 4, n = 45) whose coherence, computed from the decimal strings of
`object/4x45_lfrg.txt` after normalising each vector (Python `decimal` at 80 significant digits), is
`mu = 0.632059945386204099...` (`0.632059945386204099586234201422` to 30 digits). The coordinates are float64 values written in decimal with at least
18 significant digits; the digits above are those of these decimal strings, not extra precision of the packing.

- The live Game of Sloanes table, the published bar, lists `0.63206547` for (4, 45) (creator bmem, not marked optimal):
  this packing is lower by 5.52e-06.
- The best public file we found for this cell (outside the table) is `4x45_owhs.txt` by owhs (pull request #18 of gnikylime/GameofSloanes, open), coherence
  `0.6320647294098`: this packing is lower by 4.78e-06, above the table's 1e-8 resolution.
- It is above the listed lower bound `0.58434871`. 256 pairs of vectors are within 1e-8 of mu.

Coordinates are given one number per line in the table's layout (real parts vector by vector, then imaginary parts).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (a few seconds on a laptop, Python 3 standard library only). See `RUN_IT_YOURSELF.md`.

## Compared to

- Live table `gnikylime/GameofSloanes` `README.md`, row (4, 45): Best Coherence `0.63206547`, lower bound
  `0.58434871`, creator bmem, no optimality mark; fetched 2026-12-01T20:08:52Z, HTTP 200, sha256
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (`the-record-we-beat/live_table_snapshot.txt`).
- Best value public on 2026-12-01: `4x45_owhs.txt` by owhs, pull request #18 of gnikylime/GameofSloanes, open, coherence `0.6320647294098`,
  <https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x45_owhs.txt> (sha256 `ce5e70363907a08ce55d6d1ef4416672729afc287e6845bc876ad4cacdaeb2b2`). Not copied here.
- Other public files for this cell, none lower: `4x45_bmea.txt` (GoS #20), `4x45_bmem.txt` (table) (values and sources in
  `the-record-we-beat/README.md`).
- The same packing is also proposed to the table by the same contributor in gnikylime/GameofSloanes pull
  request #22 (draft, opened 2026-12-01); it is this object, not prior art.
- Open and closed pull requests of elder-plinius/V3R1T4S whose title names game-of-sloanes (34, read on 2026-12-01):
  none claims a (4, 45) packing lower than `4x45_owhs.txt`; no merged result here covers (4, 45).
- The `lpcl` files of loopstudioapp/science (tag v1.0, 2026-11-28) were also checked: there is no (4, 45) file among them.

## Not claimed

- Not claimed optimal, nor a global minimum.
- It is a refinement of a public packing: it was found by perturbing and re-polishing `4x45_owhs.txt` (by owhs),
  repeatedly from the best point found. It builds directly on that file.
- The search ran on a separate server; the chain of intermediate points is not included and the package does not
  rebuild the object. The claim rests on the object file and the checker only.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>); the table's (4, 45) record by its creator code bmem.
- The starting packing `4x45_owhs.txt`: owhs (pull request #18 of gnikylime/GameofSloanes, open).
- Contributor: lefrager-lab.
