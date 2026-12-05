# Game of Sloanes: 38 lines in C^5 with coherence 0.4999780767

## What

The 38 normalised vectors in C^5 of `object/5x38_lfrg.txt` have coherence 0.49997807674829790 (mpmath at 40 digits, agreeing with an exact rational computation from the file's decimal strings), which is 1.08e-5 below the live Game of Sloanes (5, 38) entry 0.49998890 (re-fetched 2026-12-01T20:36:38Z, not marked optimal, lower bound 0.48199920 respected) and 2.92e-6 below the best published file the package lists for that cell (`5x38_bmea.txt`, 0.4999809988), with every coordinate given to at least 18 significant digits; optimality is not claimed.

38 unit vectors in C^5 (d = 5, n = 38) whose coherence, computed from the decimal strings of
`object/5x38_lfrg.txt` after normalising each vector (Python `decimal` at 80 significant digits), is
`mu = 0.499978076748297900...` (`0.499978076748297900091758004945` to 30 digits). The coordinates are float64 values written in decimal with at least
18 significant digits; the digits above are those of these decimal strings, not extra precision of the packing.

- The live Game of Sloanes table lists `0.49998890` for (5, 38) (creator jrr, not marked optimal):
  this packing is lower by 1.08e-05.
- The best published packing we found for this cell is `5x38_lpcl.txt` (loopstudioapp/science, tag v1.0, 2026-11-28), coherence
  `0.4999808158274`: this packing is lower by 2.74e-06, above the table's 1e-8 resolution.
- It is above the listed lower bound `0.48199920`. 281 pairs of vectors are within 1e-8 of mu.

Coordinates are given one number per line in the table's layout (real parts vector by vector, then imaginary parts).

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (a few seconds on a laptop, Python 3 standard library only). See `RUN_IT_YOURSELF.md`.

## Compared to

- Live table `gnikylime/GameofSloanes` `README.md`, row (5, 38): Best Coherence `0.49998890`, lower bound
  `0.48199920`, creator jrr, no optimality mark; fetched 2026-12-01T20:08:52Z, HTTP 200, sha256
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (`the-record-we-beat/live_table_snapshot.txt`).
- Best value public on 2026-12-01: `5x38_lpcl.txt` from loopstudioapp/science, tag v1.0 (2026-11-28), coherence `0.4999808158274`,
  <https://raw.githubusercontent.com/loopstudioapp/science/a9b986c5/results/004-complex-line-packings/packings/5x38_lpcl.txt> (sha256 `6d25a3d707f86b3e5a6032aaf9430ae466812573ad19e58083dc7b39bbd8abf0`). Not copied here.
- Starting file (not the best published one): `5x38_bmea.txt` by bmea (GitHub TheBenMeadows), pull request #20 of gnikylime/GameofSloanes, open, coherence `0.4999809988400`,
  <https://raw.githubusercontent.com/TheBenMeadows/GameofSloanes/cd4bf5ea596b70c1eb9c65e4cad5903018f3e1ca/SubmittedPackings/5x38_bmea.txt> (sha256 `386918bcc87c79220d9738c9244850bae315e9f8f5b1bcc547f274870bbc9642`). Not copied here.
- Other published files for this cell, none lower: `5x38_bmea.txt` (V3R1T4S #1138), `5x38_grai.txt` (GoS #17), `5x38_djma.txt` (GoS #15), `5x38_jrr.txt` (table), `5x38.txt` (V3R1T4S #1138) (values and sources in
  `the-record-we-beat/README.md`).
- The same packing is also proposed to the table by the same contributor in gnikylime/GameofSloanes pull
  request #22 (draft, opened 2026-12-01); it is this object, not prior art.
- Open and closed pull requests of elder-plinius/V3R1T4S whose title names game-of-sloanes (34, read on 2026-12-01):
  none claims a (5, 38) packing lower than `5x38_lpcl.txt`; no merged result here covers (5, 38).
- The `lpcl` files of loopstudioapp/science (tag v1.0, 2026-11-28) were also checked: `5x38_lpcl.txt` is the best published (5, 38) packing, listed above.

## Not claimed

- Not claimed optimal, nor a global minimum.
- It is a refinement of a published packing: it was found by perturbing and re-polishing `5x38_bmea.txt` (by bmea (GitHub TheBenMeadows)),
  repeatedly from the best point found. It builds directly on that file.
- The search ran on a separate server; the chain of intermediate points is not included and the package does not
  rebuild the object. The claim rests on the object file and the checker only.

## Credits

- The Game of Sloanes table: John Jasper, Emily J. King and Dustin G. Mixon (arXiv:1907.07848,
  <https://github.com/gnikylime/GameofSloanes>); the table's (5, 38) record by its creator code jrr.
- The starting packing `5x38_bmea.txt`: bmea (GitHub TheBenMeadows) (pull request #20 of gnikylime/GameofSloanes, open).
- Contributor: lefrager-lab.
