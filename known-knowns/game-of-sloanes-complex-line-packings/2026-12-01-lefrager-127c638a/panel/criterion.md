# CRITERION skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (4, 42)

context: claude-code Agent subagent

## Verdict

Full success criterion met (not a partial win). Every clause of the verbatim criterion in `CLAIM.md` was checked
literally against the object file `object/4x42_lfrg.txt` (sha256 `127c638a...0f1d`, matches `SHA256SUMS`; all 13
listed files verify).

## Clause by clause

| Clause of the criterion | Check | Result |
|---|---|---|
| n unit vectors in C^d, 3 <= d <= 7 | 336 numbers = 2 x 4 x 42; d = 4 | yes |
| a (d, n) row of the live leaderboard, re-fetched live immediately before claiming | package snapshot 2026-12-01T20:08:52Z, HTTP 200; my own single plain request to the raw README at 2026-12-01T20:12:09Z: HTTP 200, same sha256 `699dbe71...502d`, row (4, 42) on line 225 unchanged | yes, row present and unchanged |
| coherence computed at >= 40 digits after normalising each vector | recomputed independently of the package checker, in exact rational arithmetic (squared inner products divided by squared norms, as Fractions of the decimal strings), square root taken at 60 digits: mu = 0.6240956396608683511132474069628604..., worst pair (0, 28), 231 pairs within 1e-8 of mu. Agrees with the package's 80-digit `decimal` value on all 30 printed digits. (mpmath is not installed here; exact rationals are a strictly stronger evaluation of the same quantity.) | yes |
| strictly lower than the listed Best Coherence `0.62416041` by at least 1e-8 | table - mu = 6.4770339e-5 (about 6477 times the threshold) | yes |
| row not marked provably optimal | notes cell of the row is empty | yes |
| mu at least the listed lower bound `0.58038100` | mu - lb = 0.0437146 | yes |
| vectors given to >= 16 significant digits | minimum 18 significant digits per coordinate (6 coordinates at 18, 76 at 19, 254 at 20) | yes |
| repository file format: real parts vector by vector, then imaginary parts | one number per line, first 168 real parts (4 per vector), then 168 imaginary parts; the stated reading order matches the table's converter as described in the checker | yes, as far as the layout can be checked from the file |

## Hidden quantifiers, stretched definitions, null models

- "Live table": the comparison is against the table's own `README.md` row, not against a stale or cached copy;
  the row did not change between the package fetch and mine.
- "Best Coherence" vs best published value: the criterion names the table value only. The table is stale for this
  cell: the open pull request #18 file `4x42_owhs.txt` (owhs) already beats the table by 2.31e-5. I fetched that
  file once (HTTP 200, sha256 `826a677d...2f934`, matches the package) and got coherence 0.6241372717195669, as
  the package states. The claimed object is lower than that file by 4.1632e-5, far above 1e-8, so the win is not
  subsumed by the existing public submission. (The open pull request #20 file `4x42_bmea.txt` is reported by the
  package at the same value to 1.5e-13; I did not fetch it. A full prior-art search is the NOVELTY skeptic's
  remit.)
- Null model "trivial transform of a known packing": a unitary, phase or permutation transform of the owhs file
  would keep its coherence; the object's coherence differs by 4.16e-5 and its active-pair count differs (231 vs
  244), so it is a different configuration, not a relabelling.
- Null model "rounding artefact": the margin over the table (6.48e-5) and over the owhs file (4.16e-5) is many
  orders of magnitude above the effect of the coordinate strings' last digits (normalisation deviation in the file
  about 2.2e-16).
- Precision wording: the coordinates are float64 values written as 18 to 20 digit decimal strings; the 30 digits
  of mu are those of these decimal strings, which the package says explicitly. No overstated precision.
- Scope limits stated by the package and kept: not claimed optimal; it is a refinement started from the owhs
  file, with credit given; the object is not rebuilt by the package (the claim rests on the file and the checker).

## confirmed_scope

confirmed_scope: The 42 unit vectors in C^4 of `object/4x42_lfrg.txt`, normalised from their decimal strings, have coherence 0.62409563966086835... (exact rational evaluation), which is 6.48e-5 below the Best Coherence 0.62416041 of the live Game of Sloanes table row (4, 42) (re-read 2026-12-01, not marked optimal, lower bound 0.58038100) and 4.16e-5 below the open pull request #18 file `4x42_owhs.txt` it was refined from, with no claim of optimality.

pass: true
