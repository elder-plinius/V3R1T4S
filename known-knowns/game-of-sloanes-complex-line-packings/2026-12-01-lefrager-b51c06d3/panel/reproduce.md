# REPRODUCE skeptic: game-of-sloanes-complex-line-packings, (d, n) = (7, 31)

context: claude-code Agent subagent

## Definition used (quoted from `CLAIM.md`, success criterion)

> coherence mu = max_{j<k} |<phi_j,phi_k>|, computed in mpmath at 40 digits after normalising each vector, is
> STRICTLY LOWER (direction: min) than the listed 'Best Coherence' by at least 1e-8 [...], the row is not marked
> provably optimal, mu is at least the listed lower bound [...], and the vectors are given to >= 16 significant
> digits in the repository's file format (real parts of all vectors vector-by-vector, then imaginary parts).

## Own checker, written before reading the author's code

From that definition only: read `object/7x31_lfrg.txt` as 2dn = 434 numbers, first 217 the real parts and next 217
the imaginary parts, d = 7 consecutive numbers per vector. Two independent routes:

1. exact rational arithmetic (`fractions.Fraction` from the decimal strings): |<v_j,v_k>|^2 / (|v_j|^2 |v_k|^2) for
   all 465 pairs exactly, maximum taken exactly, square root at 60 digits in mpmath;
2. mpmath at 40 digits as the criterion states: normalise each vector, then max |<phi_j,phi_k>|.

Results (run twice, outputs byte-identical: deterministic):

| check | result |
|---|---|
| SHA256SUMS of the package (13 files) | all OK; object sha256 `b51c06d3...6de9fac8f` matches `INDEX.csv` |
| number count | 434 = 2 * 7 * 31, all plain decimal numbers, none zero |
| significant digits per coordinate | minimum 17 (>= 16 required) |
| squared norms before normalising | between 0.9999999999999999 and 1.0000000000000002 |
| mu, exact rational route | 0.3485089688514222123421357466803215339962 |
| mu, mpmath 40 digits | 0.348508968851422212342135746680321534 (agrees to all printed digits) |
| claimed mu (`CLAIM.md` / `README.md`) | 0.3485089688... / 0.348508968851422212342135746680: matches |
| pairs within 1e-8 of mu | 325 (claimed 325) |
| table 0.34941560 - mu | 9.06631148578e-4 >= 1e-8: OK |
| best published file 0.3485093138521599 - mu | 3.45000737688e-7 >= 1e-8: OK |
| mu - lower bound 0.33806170 | 1.04472688514e-2 >= 0: OK |

## Author's checker

`sh verify-it-yourself/run_checks.sh` (run after my own check): exit 0, last line `PASS`; the output matches
`verify-it-yourself/RECEIPTS.md` line for line (mu `0.348508968851422212342135746680`, worst pair (21, 29), 325
near-ties, tampered copy rejected). The checker computes what it states (Decimal at 80 digits, same file layout,
same inner product convention); it agrees with both of my routes.

## Records the claim compares against (one plain request each, honest User-Agent, 2026-12-01T20:37:01Z)

- Live table `gnikylime/GameofSloanes` `README.md` (raw): HTTP 200, sha256
  `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`, identical to the hash in
  `the-record-we-beat/live_table_snapshot.txt`. Row at line 343, (7, 31): Best Coherence `0.34941560`, lower bound
  `0.33806170`, creator jrr, notes cell empty (not marked optimal). Matches the snapshot.
- Starting file `7x31_bmea.txt` (URL in `the-record-we-beat/README.md`): HTTP 200, sha256
  `accf82a6ee2089b168a50f6100f78a3b3a7edf28ca8af3bf01ed8e0386c01d5c` as stated. My checker gives its coherence as
  0.3485093138521599189322310158935112513346 (claimed `0.34850931385215991893`): matches. The object differs from it
  (maximum coordinate difference 0.121), so it is not a copy; its coherence is 3.45e-7 lower, well above the 1e-8
  resolution.

I did not re-download `7x31_owhs.txt`, `7x31_jrr.txt` or `7x31.txt`: all are stated as higher than `7x31_bmea.txt`
and than the table row, so they do not affect the comparison; completeness of the list of published files is for
the NOVELTY skeptic.

## Scope notes

- The claim is a finite object plus its value; it is fully re-derived from `object/7x31_lfrg.txt` with no sampling.
  The package says plainly that the search is not rebuilt (`REPRODUCE.md`, `how-we-built-it/README.md`); the claim
  does not rest on the search, so this is not a reproducibility gap for the stated claim.
- No mismatch, missing object or non-determinism found.

pass: true
