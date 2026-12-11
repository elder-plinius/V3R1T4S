# REPRODUCE skeptic: game-of-sloanes-complex-line-packings, cell (d, n) = (4, 25)

context: claude-code Agent subagent

## Definition used (quoted from the success criterion in `CLAIM.md`)

> coherence mu = max_{j<k} |<phi_j,phi_k>|, computed in mpmath at 40 digits after normalising each vector, is
> STRICTLY LOWER (direction: min) than the listed 'Best Coherence' by at least 1e-8 [...] mu is at least the listed
> lower bound [...] and the vectors are given to >= 16 significant digits in the repository's file format (real parts
> of all vectors vector-by-vector, then imaginary parts).

## Own checker (written before reading `verify-it-yourself/check_submission.py` or `how-we-built-it/`)

From the definition only: read the 200 numbers of `object/4x25_lfrg.txt`; first 100 are real parts, last 100
imaginary parts, 4 consecutive numbers per vector; normalise each vector; mu = max over the 300 pairs of
|<phi_j, phi_k>|. Two independent computations:

1. mpmath 1.3.0 at 40 digits (as the criterion requires), built from the decimal strings.
2. Exact rational arithmetic (`fractions.Fraction`) of mu^2 = max |<v_j,v_k>|^2 / (|v_j|^2 |v_k|^2) on the unnormalised
   decimal strings, square root taken at 60 digits.

As a layout control, the same computation with the coordinate-major reading gives vectors whose norms are off by up to
0.43 and mu = 0.9707; the vector-by-vector reading gives norms within 2.2e-16 of 1, so the file's layout is the
stated one.

## Results on the object

| Check | Result |
|---|---|
| sha256 of `object/4x25_lfrg.txt` | `21f5e002...ec39026`, matches `INDEX.csv` and `SHA256SUMS` |
| all 13 entries of `SHA256SUMS` | OK |
| count of numbers | 200 = 2·4·25 |
| min significant digits per coordinate | 18 (>= 16 required) |
| max abs(norm - 1) before normalising | 2.23e-16 |
| mu, mpmath 40 digits | 0.56646398320400511801730322014232943 |
| mu, exact rational then 60-digit sqrt | 0.5664639832040051180173032201423294284144 |
| worst pair (0-based) | (6, 12) in both computations |
| pairs within 1e-8 of mu | 136 |
| table value 0.56649311 minus mu | 2.9127e-05 (>= 1e-8) |
| owhs file value minus mu | 1.1859e-06 (>= 1e-8) |
| mu >= lower bound 0.53452248 | yes |

The two computations agree on every digit printed, and agree with the claimed `0.566463983204005118017303220142`
(README, RECEIPTS) and `0.5664639832040051` (INDEX.csv). Two full runs of my checker gave byte-identical output
(deterministic).

## Comparators recomputed from the source files

One honest request each (User-Agent naming V3R1T4S, HTTP 200, 2026-12-01T20:37Z):

- `4x25_owhs.txt` at the pinned commit given in the package: sha256 `2ffe8273...2bc2ad7ab` (matches the package).
  My checker: mu = 0.56646516909356978310501809488894969, pair (8, 12), 136 near-ties. Matches the package's
  `0.56646516909356978310`. The object is lower by 1.1859e-06.
- `4x25_hlc.txt` (table file): sha256 `4601ac05...c34340e9` (matches). mu = 0.56649310966644066016610466503220131, pair
  (4, 16). Matches the package and the table's 0.56649311.
- Live table `README.md`: sha256 `699dbe7157363e568d11e019a0ea98178ec9f52f8834e900587c162801b0502d`, identical to
  the snapshot hash; row (4, 25) at line 208 reads Best Coherence
  0.56649311, lower bound 0.53452248, creator hlc, empty notes column (not marked optimal), as in
  `the-record-we-beat/live_table_snapshot.txt`.

## Author's checker (read after the above)

`verify-it-yourself/check_submission.py` implements the same definition (Decimal, 80 digits, same layout, same
thresholds). `sh verify-it-yourself/run_checks.sh` prints exactly the output in `verify-it-yourself/RECEIPTS.md`, ends
with `PASS`, and its tamper test (first coordinate + 0.05) is rejected. `REPRODUCE.md` and `RUN_IT_YOURSELF.md` are
identical.

## Notes

- No proof steps and no exhaustive search are claimed; the claim is a value of an explicit object, fully reproduced
  from the file.
- The search that produced the object is not rebuilt by the package (stated openly in `REPRODUCE.md` and
  `HOW_WE_FOUND_IT.md`); this does not affect the value, which rests only on the object file. The "control"
  number 0.5664663114994 in `HOW_WE_FOUND_IT.md` (re-polish of the owhs file alone) was not reproduced and is
  contributor text, not part of the claim.
- Whether any other published packing for (4, 25) is lower is the NOVELTY skeptic's question; I checked only the two
  files the package names.

No mismatch, missing object or non-determinism found.

pass: true
