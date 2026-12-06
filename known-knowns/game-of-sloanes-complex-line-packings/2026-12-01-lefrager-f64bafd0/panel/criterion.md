# CRITERION skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (5, 38)

context: claude-code Agent subagent

## What I checked, clause by clause

Success criterion (verbatim in `CLAIM.md`), checked literally against `object/5x38_lfrg.txt`
(sha256 `f64bafd03942c26eb8c685268c6bcc5150bd27bedc7d47301f88b0759040e27e`, matches `SHA256SUMS`; all 13 listed hashes OK).

| Clause | Evidence | Met |
|---|---|---|
| n unit vectors in C^d, 3 <= d <= 7 | d = 5, n = 38; file has 380 = 2dn numbers; vectors normalised before measuring (max deviation of raw norms from 1: 1.9e-16) | yes |
| A (d, n) row of the live table, re-fetched live | I re-fetched `https://raw.githubusercontent.com/gnikylime/GameofSloanes/main/README.md` once with an honest client on 2026-12-01T20:36:38Z: HTTP 200, sha256 `699dbe71...b0502d`, identical to the package snapshot of 20:08:52Z. Row (line 265): Best Coherence `0.49998890`, lower bound `0.48199920`, creator jrr, notes empty | yes |
| mu computed in mpmath at 40 digits after normalising | My own script (separate from the package checker): mpmath at 40 digits gives mu = `0.499978076748297900091758`, worst pair (5, 18), 281 pairs within 1e-8. A second exact-rational computation of max |<u,v>|^2 / (|u|^2 |v|^2) from the decimal strings agrees on all 24 digits shown. The package checker (`decimal`, 80 digits) prints the same digits | yes |
| Strictly lower than the listed Best Coherence by at least 1e-8 | 0.49998890 - mu = 1.0823e-5. Checked exactly in rationals: mu^2 <= (0.49998890 - 1e-8)^2 | yes |
| Row not marked provably optimal | notes cell is empty in the live row | yes |
| mu >= listed lower bound | mu - 0.48199920 = 0.01798; no sign of a bug | yes |
| >= 16 significant digits, repository layout | every coordinate has 18 to 20 significant digits as written (minimum 18); one number per line, 190 real parts vector by vector, then 190 imaginary parts, matching the checker and the table's reader as described | yes |

`sh verify-it-yourself/run_checks.sh` run locally: last line `PASS`, tampered copy rejected.

## Hidden quantifiers, stretched definitions, null models

- The bar is the live table value. The table's own file `5x38_jrr.txt` has true coherence 0.4999889034 (reported in
  `verify-it-yourself/RECEIPTS.md`), slightly above the rounded table entry; this makes no difference here, since the
  margin is 1.08e-5.
- Subsumption by already published work: open pull requests carry lower files than the table. The best one listed,
  `5x38_bmea.txt` (bmea, PR #20 of gnikylime/GameofSloanes and PR #1138 of V3R1T4S, both open), has coherence
  0.4999809988. The claimed packing is lower by 2.92e-6, which is about 290 times the 1e-8 resolution. I confirmed
  exactly in rationals that mu <= 0.4999809988399788 - 1e-8. So the win is not subsumed by any file the package lists.
  Whether there are other public (5, 38) files is for NOVELTY to check. I do not confirm "below every published
  packing" more widely than the files listed.
- Null model: the packing is a refinement of `5x38_bmea.txt` and says so, with credit. The package's control
  (`HOW_WE_FOUND_IT.md`, contributor text that I did not re-run) reports that a plain re-polish of the starting file
  reaches only 0.4999807241, so the 2.9e-6 gain is not explained by polishing the starting file again. The criterion
  does not require a new basin, and the object meets it whatever the provenance.
- Precision wording: the coordinates are float64 values written as 18 to 20 digit decimal strings. The README says
  explicitly that the long digit strings of mu are digits of those strings and not extra precision of the packing.
  The criterion needs only >= 16 significant digits, so this is not overstated.
- The object is not rebuilt by the package, which says so plainly. That does not matter for the criterion, which
  is about the object only.
- Minor: `CLAIM.md` and `REPRODUCE.md` are not listed in `SHA256SUMS` (`REPRODUCE.md` is byte-identical to
  `RUN_IT_YOURSELF.md`, which is listed). This does not affect the criterion.

## Verdict

Full success criterion met (not a partial win). It is a genuine, non-subsumed improvement over the live table row
and over the best published file listed for the cell.

confirmed_scope: The 38 normalised vectors in C^5 of `object/5x38_lfrg.txt` have coherence 0.49997807674829790 (mpmath at 40 digits, agreeing with an exact rational computation from the file's decimal strings), which is 1.08e-5 below the live Game of Sloanes (5, 38) entry 0.49998890 (re-fetched 2026-12-01T20:36:38Z, not marked optimal, lower bound 0.48199920 respected) and 2.92e-6 below the best published file the package lists for that cell (`5x38_bmea.txt`, 0.4999809988), with every coordinate given to at least 18 significant digits; optimality is not claimed.

pass: true
