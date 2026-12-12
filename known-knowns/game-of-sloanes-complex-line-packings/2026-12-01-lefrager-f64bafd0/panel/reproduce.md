# REPRODUCE skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (5, 38)

context: claude-code Agent subagent

## Definition used (quoted from `CLAIM.md`, success criterion)

> coherence mu = max_{j<k} |<phi_j,phi_k>|, computed in mpmath at 40 digits after normalising each vector, is
> STRICTLY LOWER (direction: min) than the listed 'Best Coherence' by at least 1e-8 [...] mu is at least the listed
> lower bound [...] and the vectors are given to >= 16 significant digits in the repository's file format (real
> parts of all vectors vector-by-vector, then imaginary parts).

## Independent checker (written before reading the package's checker)

My own script, not derived from `verify-it-yourself/`. It reads `object/5x38_lfrg.txt` as 2dn = 380 tokens, the first
190 as real parts and the last 190 as imaginary parts, d = 5 consecutive per vector. It then:

1. computes mu in mpmath at 40 digits (mpmath 1.3.0) after normalising each vector, as the criterion says;
2. computes mu^2 exactly in rational arithmetic (`fractions.Fraction` taken from the decimal strings), as
   max_{j<k} |<a_j,a_k>|^2 / (|a_j|^2 |a_k|^2), and takes the square root afterwards. No rounding happens before
   the comparison;
3. compares mu^2 exactly with (0.49998890 - 1e-8)^2 and with 0.48199920^2;
4. counts the significant digits of each coordinate as written.

Results:

| item | value |
|---|---|
| sha256 of `object/5x38_lfrg.txt` | `f64bafd03942c26eb8c685268c6bcc5150bd27bedc7d47301f88b0759040e27e` (matches `SHA256SUMS` and `INDEX.csv`; `sha256sum -c SHA256SUMS`: all 13 files OK) |
| token count | 380 = 2 x 5 x 38 |
| significant digits per coordinate | min 18, max 20 (>= 16 required) |
| max over j of abs(norm(a_j) - 1) | 1.88e-16 (float64-level; normalised before computing mu, as the definition says) |
| mu from the file's decimal strings, mpmath at 40-digit working precision (35 digits shown) | `0.49997807674829790009175800494479022` |
| mu from the file's decimal strings, exact rational (Fraction) then sqrt | `0.49997807674829790009175800494479022009568...` |
| worst pair (0-based) | (5, 18), the same in both computations |
| pairs within 1e-8 of mu | 281 |
| table 0.49998890 - mu | 1.0823e-05 (>= 1e-8; also checked exactly: mu^2 <= (0.49998890 - 1e-8)^2 is True) |
| mu >= lower bound 0.48199920 | True (exact) |

The digits past about the 16th belong to the decimal strings as written. They are not extra precision of the packing, whose coordinates are float64 values. The claimed value `0.499978076748297900091758004945` (README, 30 digits) agrees with both computations on every
printed digit. The worst pair (5, 18) and the 281 count also agree with the package. `INDEX.csv` value
`0.4999780767482979` is that value rounded. I ran my checker twice and got byte-identical output (same md5), so
the result is deterministic.

## Comparison file re-checked

- The live table: `https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md` fetched once with an
  honest User-Agent at 2026-12-01T20:36:30Z, HTTP 200, sha256 `699dbe71...b0502d`. This is identical to the
  package's snapshot. Row at line 265: `5 | 38 | 0.49998890 | 0.48199920 | jrr`, notes cell empty, so the row is not
  marked optimal.
- The best published file the package names, `5x38_bmea.txt` (pinned commit URL in `the-record-we-beat/README.md`):
  fetched once at the same time, HTTP 200, sha256 `386918bc...bbc9642`, which matches. My checker gives mu =
  `0.49998099883997889999298984588238146` (mpmath and exact agree), worst pair (2, 7), 272 near-ties. These agree
  with `verify-it-yourself/RECEIPTS.md`. The claimed packing is lower by 2.922e-06 (>= 1e-8).
- The four other listed files: I fetched each once at 2026-12-01T20:37:43Z from the pinned URLs in
  `the-record-we-beat/README.md`, and all returned HTTP 200. Every sha256 matches the README. My checker (mpmath and
  exact agree) gives these values:
  - `5x38_grai.txt`: `0.4999857906170948875941820644589`, pair (28, 35), 4 near-ties.
  - `5x38_djma.txt`: `0.4999864756948050055874760584612`, pair (2, 35), 1 near-tie.
  - `5x38_jrr.txt` (the table file): `0.4999889033503093329992346921091`, pair (7, 37), 281 near-ties.
  - #1138 `5x38.txt`: `0.4999946670660446461252516263905`, pair (16, 20), 263 near-ties.

  All four agree with `verify-it-yourself/RECEIPTS.md`, and all are above the claimed mu. Whether the list of
  published files is complete is the NOVELTY skeptic's question.

## Package's own checker

`verify-it-yourself/check_submission.py` uses Python `decimal` at 80 digits with the same layout and the same
definition. I ran `sh verify-it-yourself/run_checks.sh` on a copy of `claim/`. Its output matches
`verify-it-yourself/RECEIPTS.md` line for line: same mu, worst pair (5, 18), 281 ties, `PASS`; the tampered copy
(first coordinate +0.05) is rejected; final `PASS`. Nothing in the checker deviates from the definition.

## Proof steps / exhaustiveness

There is no proof and no exhaustive-search claim. The claim is a finite numerical certificate, and I recomputed
all 703 pairs exactly. "Not optimal" is stated explicitly. The object is not rebuilt from the search, and the
package says so (`REPRODUCE.md`, "Rebuilding"). The claim rests only on the object file. I recomputed that file in
full, so the missing rebuild does not block reproduction of the claimed value.

## Mismatches found

None.

pass: true
