# REPRODUCE skeptic: game-of-sloanes-complex-line-packings, (d, n) = (4, 42)

context: claude-code Agent subagent

## Definition used (quoted from the success criterion in `CLAIM.md`)

> coherence mu = max_{j<k} |<phi_j,phi_k>|, computed in mpmath at 40 digits after normalising each vector, is
> STRICTLY LOWER (direction: min) than the listed 'Best Coherence' by at least 1e-8 [...] mu is at least the listed
> lower bound [...] and the vectors are given to >= 16 significant digits in the repository's file format (real
> parts of all vectors vector-by-vector, then imaginary parts).

## Own checker (written before reading `verify-it-yourself/`)

From the definition only: parse the 2dn = 336 decimal strings of `object/4x42_lfrg.txt`, real parts first
(vector j, component i at position 4j+i), then imaginary parts; compute every |<phi_j,phi_k>|^2 for the 861 pairs
in exact rational arithmetic (`fractions.Fraction`, dividing by the exact squared norms), take the maximum, and take
its square root at 80 digits; independently recompute mu in mpmath 1.3.0 at `mp.dps = 40` after normalising.

Results:

- 336 tokens, all plain decimals; significant digits per coordinate 18 to 20 (>= 16: yes).
- Raw squared norms in [0.9999999999999998, 1.0000000000000004] (the vectors are unit up to float64 rounding).
- Exact-rational mu = `0.62409563966086835111324740696286040935...`, attained at pair (0, 28) (0-based).
- mpmath dps=40 mu = `0.6240956396608683511132474069628604093522`; differs from the exact value by 4e-41.
- Pairs within 1e-8 of mu: 231 (matches the claim).
- Table value 0.62416041 minus mu = 6.477e-05 >= 1e-8: yes.
- Lower bound 0.58038100 <= mu: yes.
- Owhs file value 0.6241372717195669 minus mu = 4.163e-05 >= 1e-8: yes.
- Two runs give byte-identical output (deterministic).
- Layout check: reading the same file component-by-component instead gives squared norms from 0.20 to 2.25 and
  mu = 0.958, so the vector-by-vector layout is the one the data was written in; and the same checker on the table's
  own `4x42_hlc.txt` gives 0.624160413735732..., matching the table's 0.62416041, which confirms the layout
  convention.

All claimed values agree with mine: `0.624095639660868351113247406963` (README, 30 digits), `0.6240956396608683`
(INDEX.csv), `0.6240956396609` and `0.6240956397` (rounded forms), 231 tight pairs.

## Published comparison files

One plain request each (User-Agent naming V3R1T4S, all HTTP 200, 2026-12-01T20:12:46Z) to the three URLs in
`the-record-we-beat/README.md`; sha256 of each download matches the package:

| file | sha256 (matches) | mu, own exact-rational checker | tight pairs |
|---|---|---|---|
| 4x42_owhs.txt | 826a677d...2f934 yes | 0.624137271719566919289353415527 | 244 |
| 4x42_bmea.txt | f19d82be...a117 yes | 0.624137271719714270096836890604 | 244 |
| 4x42_hlc.txt | fb6e6899...a364 yes | 0.624160413735732026248054242749 | 243 |

These match the package's stated values to every printed digit. The claimed packing is below each by > 4e-05.
(Whether these are all the published packings for the cell, and the live table's current state, is for the
NOVELTY skeptic; the saved snapshot `the-record-we-beat/live_table_snapshot.txt` shows the row 0.62416041 /
0.58038100 / hlc with an empty notes cell, i.e. not marked optimal.)

## Author's checker

Read after mine. `sh verify-it-yourself/run_checks.sh` run twice on a copy: exit 0, last line `PASS`, identical
output both times and identical to `verify-it-yourself/RECEIPTS.md`; the tamper test rejects a copy with one
coordinate moved by 0.05. Its method (Decimal at 80 digits, same layout, same inequalities) agrees with the
definition. `sha256sum -c SHA256SUMS`: all 13 files OK.

## Notes (not failures)

- The README's sha256 `699dbe...` is that of the fetched table README (recorded inside the snapshot as
  `README_SHA256`), not of the snapshot file itself; consistent.
- The coordinates are float64 values written with 18 to 20 decimal digits; mu is exact for these decimal strings,
  which is what the criterion asks for. No claim of extra precision is made.
- The object is not rebuilt by the package (stated openly); the claim rests on the object file, which reproduces.

No mismatch, missing object or non-determinism found.

pass: true
