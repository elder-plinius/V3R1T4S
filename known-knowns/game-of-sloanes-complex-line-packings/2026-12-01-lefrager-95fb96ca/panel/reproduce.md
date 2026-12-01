# REPRODUCE skeptic: game-of-sloanes-complex-line-packings, cell (6, 45)

context: claude-code Agent subagent

## Definition used (quoted from `CLAIM.md`, success criterion)

> coherence mu = max_{j<k} |<phi_j,phi_k>|, computed in mpmath at 40 digits after normalising each vector, is
> STRICTLY LOWER (direction: min) than the listed 'Best Coherence' by at least 1e-8 [...] mu is at least the listed
> lower bound [...] and the vectors are given to >= 16 significant digits in the repository's file format (real parts
> of all vectors vector-by-vector, then imaginary parts).

## Independent checker (written before reading the author's code)

My own script (Python standard library, run with `python3 -I`) reads the 540 numbers of `object/6x45_lfrg.txt`,
parses each decimal string as an exact `Fraction`, takes the first 270 as real parts and the last 270 as imaginary
parts, vector j = entries 6j..6j+5 (vector-by-vector). For every pair j<k it computes exactly, in rational arithmetic,
|<x_j,x_k>|^2 / (|x_j|^2 |x_k|^2) (so normalisation introduces no rounding), takes the exact maximum, and only then
takes a square root in `decimal` at 60 digits. mpmath is not installed here; exact rationals plus a 60-digit square
root are at least as precise as mpmath at 40 digits.

Results:

- `sha256sum -c SHA256SUMS`: all 13 files OK; object sha256 `95fb96ca...44eca` matches `INDEX.csv`.
- 540 numbers, all plain decimals, minimum 16 significant digits per coordinate (>= 16 required: met).
- max | ||x_j|| - 1 | = 1.97e-16 (the file's vectors are unit to float64 precision; normalised anyway).
- mu = 0.450349818372059093072487359484466... ; agrees with the claimed `0.450349818372059093072487359484`
  on all 30 printed digits and with `INDEX.csv` `0.4503498183720590`.
- Pairs within 1e-8 of mu: 416 (claimed 416).
- Table value 0.45132430 - mu = 9.7448e-4 >= 1e-8: met. mu >= lower bound 0.41931393: met.
- Layout control: reading the same file coordinate-major instead gives mu = 0.8625 (so the layout matters). To
  confirm the layout against the table itself, I fetched the table's own file `6x45_hlc.txt` (one plain request,
  honest User-Agent, HTTP 200, 2026-12-01T20:36:30Z, sha256 `d3f00db7...124da`, same as listed): read
  vector-by-vector, my checker gives 0.45132429503473, which rounds to the table's 0.45132430. The interpretation
  is the table's.
- Best published file compared: `6x45_bmea.txt` (same request run, HTTP 200, sha256 `b197df4b...c990`, matching
  the package). My checker gives 0.450350634102897258249016..., agreeing with the package's figure; it minus the
  object's mu = 8.157e-7 >= 1e-8. The object is therefore a distinct, strictly lower packing than its starting file.
- Live table row re-read: `README.md` re-fetched at 2026-12-01T20:36:43Z, HTTP 200, sha256 `699dbe71...502d`,
  identical to the package snapshot; line 316 still reads (6, 45), 0.45132430, lower bound 0.41931393, hlc, notes
  column empty (no optimality mark).

## Author's checker

After the above, I read and ran `sh verify-it-yourself/run_checks.sh` twice: exit 0 both times, byte-identical
output, last line `PASS`, identical to `verify-it-yourself/RECEIPTS.md`. Its numbers (mu to 30 digits, 416 ties,
margins) agree with mine. Its tamper test (first coordinate +0.05) is rejected as stated. Its logic matches the
definition (vector-by-vector layout, normalisation, Hermitian inner product, `decimal` at 80 digits).

## Determinism and what is not reproduced

The value is a deterministic function of the object file; both checkers are deterministic and agree. The search
that produced the object is not rebuildable from the package (stated openly in `README.md` and `REPRODUCE.md`);
the claim is about the object, not the search, so this does not affect it. The control figure in
`HOW_WE_FOUND_IT.md` (re-polishing the starting file alone reaches 0.4503506513042) is contributor text I did not
re-run; it is not part of the claim. There are no proof steps to re-derive: the claim is a finite computation over
all 990 pairs, done exhaustively here, not by sampling.

No mismatch, missing object or non-determinism found.

pass: true
