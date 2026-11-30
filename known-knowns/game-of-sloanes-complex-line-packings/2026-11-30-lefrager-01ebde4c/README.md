# Game of Sloanes: 44 lines in C^4 with coherence 0.63028261

## What

44 unit vectors in C^4 (d=4, n=44) with coherence mu = 0.630282611276761939288610794590016924270898302621630076603504 (60 digits from the decimal strings of object/4x44_new.txt after normalising each vector), lower by 4.872324e-8 than the live GameofSloanes table Best Coherence 0.63028266 for (4, 44) (row not marked optimal, fetched 2026-11-30T22:18:38Z) and by 4.4679e-8 than the upstream file CurrentBestPackings/4x44_hlc.txt, above the lower bound 0.58309519, coordinates given to >= 18 significant digits in the table's layout, on a row claimed by no open pull request.

44 unit vectors in C^4 (d = 4, n = 44) whose coherence, computed with 60 correct digits from the decimal strings of
`object/4x44_new.txt` after normalising each vector, is
`mu = 0.630282611276761939288610794590016924270898302621630076603504`. The live Game of Sloanes table lists
`0.63028266` for (4, 44) (creator hlc, not marked optimal), so this is lower by 4.87e-8, above the table's 1e-8
resolution. It is also 4.47e-8 below the coherence of the upstream file `4x44_hlc.txt`, and above the listed lower
bound 0.58309519. Coordinates are given with at least 18 significant digits, one number per line, in the table's
layout (real parts vector by vector, then imaginary parts). 250 pairs are tied at the maximum.

## Check it yourself

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS` (under a second on a laptop, Python 3 standard library only). To rebuild the object
from the upstream record: `sh how-we-built-it/reproduce.sh` (about a minute; see `RUN_IT_YOURSELF.md`).

## Compared to

- Live table `gnikylime/GameofSloanes` `README.md`, row (4, 44): Best Coherence `0.63028266`, lower bound
  `0.58309519`, creator hlc, no optimality mark; fetched 2026-11-30T22:18:38Z, HTTP 200, sha256
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d` (`the-record-we-beat/live_table_snapshot.txt`).
- Upstream file <https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/CurrentBestPackings/4x44_hlc.txt>
  (sha256 `f8d096470b95f9eb4e919538c2415ca285c3be479735a7b1d5916a967b6ec2a9`): coherence
  `0.630282655955502610389768419050351557203020100084013934797595` (60 digits from its decimal strings).
- Open pull requests: none of the 10 open on `gnikylime/GameofSloanes` adds a 4x44 file, and none of the 31 open on
  this repository for this target mentions (4, 44); no merged result here covers (4, 44).

## Not claimed

- Not claimed optimal, nor a global minimum. The margin, 4.9e-8, is small: it is above the table's 1e-8 resolution,
  not by much.
- The coordinates are float64 values written in decimal; the 60-digit coherence is that of these decimal strings.
- The packing is a neighbouring basin of the hlc record, found by perturbing it: it builds directly on that record.

## Credits

- The Game of Sloanes table and the record we started from: John Jasper, Emily J. King and Dustin G. Mixon
  (arXiv:1907.07848, <https://github.com/gnikylime/GameofSloanes>); the (4, 44) record by its creator code hlc.
- Optimiser code adapted from the solvers of the earlier (3, 34) package in this repository
  (`known-knowns/game-of-sloanes-complex-line-packings/2026-11-17-lefrager-7b074535/`).
- Contributor: lefrager.
