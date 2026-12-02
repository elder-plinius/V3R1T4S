# REPRODUCE skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (5, 34)

context: claude-code Agent subagent

## Definition used (quoted from the success criterion in the target's success criterion in the V3R1T4S bank (`game-of-sloanes-complex-line-packings`))

> coherence mu = max_{j<k} |<phi_j,phi_k>|, computed in mpmath at 40 digits after normalising each vector,
> is STRICTLY LOWER (direction: min) than the listed 'Best Coherence' by at least 1e-8 [...] the row is not
> marked provably optimal, mu is at least the listed lower bound [...] and the vectors are given to >= 16
> significant digits in the repository's file format (real parts of all vectors vector-by-vector, then
> imaginary parts).

## My own checker (written before reading `verify-it-yourself/`)

Written from the definition above only. It reads the 2dn = 340 tokens of `object/5x34_lfrg.txt`
(token j*5+i = Re of coordinate i of vector j, token 170+j*5+i = Im), and computes mu two independent ways:

1. Exact rational arithmetic (`fractions.Fraction` from the decimal strings): for every pair j<k,
   |<a_j,a_k>|^2 / (|a_j|^2 |a_k|^2) exactly, max taken exactly, square root only at the end (mpmath, 40 and 60 digits).
2. The criterion's own pipeline: mpmath at 40 digits, normalise each vector, max over pairs of |<phi_j,phi_k>|.

Results:

| quantity | value |
|---|---|
| sha256 of `object/5x34_lfrg.txt` | `a86cf4608e18eb4a571a02b7e8099cadb36b6f3b8b7cd80e066ad38b1e0696a1` (matches `SHA256SUMS` and `INDEX.csv`) |
| token count | 340 = 2 x 5 x 34, all finite decimal strings |
| min significant digits per coordinate | 18 (>= 16 required) |
| mu, exact rationals, 40 digits | `0.4969525386302549736378294013831828128013` |
| mu, mpmath 40 digits after normalising | `0.4969525386302549736378294013831828128014` (agrees with the exact value to the last digit of the 40-digit working precision) |
| pairs within 1e-8 of mu | 249 |
| max \| \|\|a_j\|\|^2 - 1 \| in the file | 5.1e-16 (vectors are unit up to float64 rounding; normalised anyway) |

The claimed value `0.496952538630254973637829401383` (30 digits, `README.md`) and `0.4969525386302549` (`INDEX.csv`)
agree with mine on every printed digit. The claimed 249 near-tight pairs agree.

## Properties against the criterion

- Table row (5, 34), live `gnikylime/GameofSloanes` `README.md`: I fetched it once with an honest client
  (2026-12-01T20:36:32Z, HTTP 200). sha256 `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`,
  identical to the claim's snapshot; line 261 is verbatim the row in `the-record-we-beat/live_table_snapshot.txt`:
  Best Coherence `0.49721217`, lower bound `0.46732302`, creator jrr, notes column empty (not marked optimal).
- Margin vs table: 0.49721217 - mu = 2.5963e-4 >= 1e-8. PASS.
- Lower bound: mu = 0.49695... >= 0.46732302. PASS.
- Digits: >= 16 significant digits on every coordinate (min 18). PASS.
- Format: real parts vector by vector, then imaginary parts, one number per line. PASS.

## Published files listed in `the-record-we-beat/README.md` (re-fetched, one honest request each, HTTP 200)

| file | sha256 (matches claim) | my mu (exact rationals, 40 digits) | claimed |
|---|---|---|---|
| `5x34_owhs.txt` (owhs, PR #18) | `2442069e...cd91` yes | `0.4969730491572736209770214826814436739970` | `0.49697304915727362097` (agrees) |
| `5x34.txt` (PR #1147) | `f47333f4...11f3` yes | `0.4972121722955570375009530330544428834857` | `0.49721217229555703750` (agrees) |
| `5x34_jrr.txt` (table file) | `11e29cbe...4d68` yes | `0.4972121723059345480241712663096255115571` | `0.49721217230593454802` (agrees) |

Margin of the claimed object below `5x34_owhs.txt`: 2.0511e-5 >= 1e-8. The object is a different packing from all three
(different coherence). Whether these three are the only published (5, 34) files is the NOVELTY skeptic's question;
I only checked the values the package states.

## Author's checker (read and run after my own)

`verify-it-yourself/check_submission.py` reads the same layout, normalises, and computes mu in `decimal` at 80 digits;
its logic matches the definition (Re/Im of conj(a).b written out correctly, ties counted with 1e-8). `sh
verify-it-yourself/run_checks.sh` run twice from the package folder: byte-identical output, identical to
`verify-it-yourself/RECEIPTS.md` (mu `0.496952538630254973637829401383`, worst pair (2, 23), 249 tied pairs, table
margin 2.596314e-4, best-file margin 2.051053e-5, tampered copy rejected, last line `PASS`). All 13 entries of
`SHA256SUMS` verify. `REPRODUCE.md` and `RUN_IT_YOURSELF.md` are identical.

## Not reproduced (and not claimed)

The search that produced the object (`HOW_WE_FOUND_IT.md`, "contributor text, unverified"), including the control
value `0.4969730090337` from re-polishing the starting file, is not rebuilt by the package and I did not rebuild it.
The claim rests on the object file alone, which is deterministic and fully re-checkable; this does not affect the
verdict. Not an exhaustive search claim, so no sampling issue arises.

## Verdict

Every property of the success criterion and the claimed value were reproduced from the saved object by an
independent checker (exact rational and 40-digit mpmath), with no mismatch, missing object or non-determinism.

pass: true
