# Game of Sloanes: 45 lines in C^6 with coherence 0.4503498184

## What

The 45 normalised vectors in C^6 of `object/6x45_lfrg.txt` (sha256 95fb96caeb236dba5f8467615c4ffeea7653da36bbf26ecb945e5a34c7544eca), computed with mpmath at 40-digit working precision from the file's decimal strings (float64 coordinates), have coherence 0.45034981837206, which is 9.74e-4 below the live Game of Sloanes (6, 45) value 0.45132430 (not marked optimal, lower bound 0.41931393) and 8.16e-7 below the coherence 0.45035063410290 of the published file 6x45_bmea.txt (sha256 b197df4be95fd38c4ea50cfb785eb5dfc8d218f9ad10196443da19d098b5c990), which the package names as its seed; no optimality is claimed.

45 unit vectors in C^6 (d = 6, n = 45) whose coherence, computed from the decimal strings of
`object/6x45_lfrg.txt` after normalising each vector (Python `decimal` at 80 significant digits), is
`mu = 0.450349818372059093...` (`0.450349818372059093072487359484` to 30 digits). The coordinates are float64 values written in decimal with at least
16 significant digits; the digits above are those of these decimal strings, not extra precision of the packing.

- The live Game of Sloanes table lists `0.45132430` for (6, 45) (creator hlc, not marked optimal):
  this packing is lower by 9.74e-04.
- The best published packing we found for this cell is `6x45_bmea.txt` by bmea (GitHub TheBenMeadows) (object of pull request #1185 of elder-plinius/V3R1T4S, open), coherence
  `0.4503506341029`: this packing is lower by 8.16e-07, above the table's 1e-8 resolution.
- It is above the listed lower bound `0.41931393`. 416 pairs of vectors are within 1e-8 of mu.

Coordinates are given one number per line in the table's layout (real parts vector by vector, then imaginary parts).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (a few seconds on a laptop, Python 3 standard library only). See `RUN_IT_YOURSELF.md`.

## Compared to

- Live table `gnikylime/GameofSloanes` `README.md`, row (6, 45): Best Coherence `0.45132430`, lower bound
  `0.41931393`, creator hlc, no optimality mark; fetched 2026-12-01T20:08:52Z, HTTP 200, sha256
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (`the-record-we-beat/live_table_snapshot.txt`).
- Best value public on 2026-12-01: `6x45_bmea.txt` by bmea (GitHub TheBenMeadows), object of pull request #1185 of elder-plinius/V3R1T4S, open, coherence `0.4503506341029`,
  <https://raw.githubusercontent.com/TheBenMeadows/V3R1T4S/ea95e1d34bef2e00900749b7fdbd9893f27756eb/known-knowns/game-of-sloanes-complex-line-packings/2026-11-19-benjamin-meadows-b197df4b/object/6x45_bmea.txt> (sha256 `b197df4be95fd38c4ea50cfb785eb5dfc8d218f9ad10196443da19d098b5c990`). Not copied here.
- Other published files for this cell, none lower: `6x45_grai.txt` (GoS #17), `6x45_djma.txt` (GoS #15), `6x45_sol.txt` (GoS #14), `6x45_bmea.txt` (GoS #20), `6x45_hlc.txt` (table) (values and sources in
  `the-record-we-beat/README.md`).
- The same packing is also proposed to the table by the same contributor in gnikylime/GameofSloanes pull
  request #22 (draft, opened 2026-12-01); it is this object, not prior art.
- Open and closed pull requests of elder-plinius/V3R1T4S whose title names game-of-sloanes (34, read on 2026-12-01):
  none claims a (6, 45) packing lower than `6x45_bmea.txt`; no merged result here covers (6, 45).

## Not claimed

- Not claimed optimal, nor a global minimum.
- It is a refinement of a published packing: it was found by perturbing and re-polishing `6x45_bmea.txt` (by bmea (GitHub TheBenMeadows)),
  repeatedly from the best point found. It builds directly on that file.
- The search ran on a separate server; the chain of intermediate points is not included and the package does not
  rebuild the object. The claim rests on the object file and the checker only.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>); the table's (6, 45) record by its creator code hlc.
- The starting packing `6x45_bmea.txt`: bmea (GitHub TheBenMeadows) (object of pull request #1185 of elder-plinius/V3R1T4S, open).
- Contributor: lefrager-lab.
