# REPRODUCE skeptic: game-of-sloanes-complex-line-packings, cell (4, 45)

context: claude-code Agent subagent

## Definition used (quoted from the success criterion in the target's success criterion in the V3R1T4S bank (`game-of-sloanes-complex-line-packings`))

> coherence mu = max_{j<k} |<phi_j,phi_k>|, computed in mpmath at 40 digits after normalising each vector, is
> STRICTLY LOWER (direction: min) than the listed 'Best Coherence' by at least 1e-8 [...] mu is at least the listed
> lower bound [...] and the vectors are given to >= 16 significant digits in the repository's file format (real
> parts of all vectors vector-by-vector, then imaginary parts).

## Own checkers, written before reading the author's code

1. mpmath 1.3.0 checker: reads the 360 numbers of `object/4x45_lfrg.txt`; the first 180 are real parts and the last
   180 imaginary parts, 4 consecutive numbers per vector. It normalises each vector, computes |<phi_j,phi_k>| for
   all 990 pairs and takes the maximum. Run at 40 and at 80 digits.
2. Exact rational checker (Python `fractions`): mu^2 = max |<u,v>|^2 / (|u|^2 |v|^2) is a rational function of the
   decimal strings, so it is computed exactly. The comparisons with the table value and the lower bound are done on
   the squares, exactly. The square root is evaluated to 60 digits of working precision.

The coordinates are float64 values written as decimal strings. Digits of mu beyond about 16 are digits of those
strings, not extra precision of the packing. The claim has no proof steps: it is a direct computation on the object.

## Results

| Check | Result |
|---|---|
| `sha256sum -c SHA256SUMS` (13 files) | all OK; object sha256 `fe54f32b...6535a` matches `INDEX.csv` |
| Format | 360 numbers = 2*4*45, all finite decimals, at least 18 significant digits each (>= 16 required) |
| mu, mpmath 40 digits | `0.63205994538620409958623420142202631` |
| mu, mpmath 80 digits | identical, on all 35 printed digits, to the value computed at 40 digits of working precision |
| mu, exact rational | `0.632059945386204099586234201422026307...`, agrees with both |
| Claimed value `0.632059945386204099586234201422` (`README.md`) | matches on all 30 digits |
| Table `0.63206547` minus mu | `5.5246e-6` >= 1e-8 (exact: mu^2 <= (T - 1e-8)^2 holds) |
| Lower bound `0.58434871` | mu >= LB (exact) |
| Pairs within 1e-8 of mu | 256, as claimed |
| Determinism | two runs of the mpmath checker are byte-identical |

The row's optimality mark (empty) and the table values are taken from `the-record-we-beat/live_table_snapshot.txt`.
I did not re-fetch the live table: that check belongs to the NOVELTY skeptic.

## The author's checker (read and run after mine)

`verify-it-yourself/check_submission.py` (Python `decimal`, 80 digits) uses the same file layout and definition.
`sh verify-it-yourself/run_checks.sh` was run twice: the two outputs are byte-identical, end in `PASS`, and match the
`run_checks.sh` block of `verify-it-yourself/RECEIPTS.md` line for line (mu, worst pair (5, 38), 256 tied pairs,
gaps 5.524614e-6 to the table and 4.784024e-6 to the best published file). The tamper test (+0.05 on one
coordinate) is rejected.

## Comparison file

I downloaded `4x45_owhs.txt` once from the pinned-commit URL in `the-record-we-beat/README.md`
(<https://raw.githubusercontent.com/owhs/GameofSloanes/b0f64bccff9751542f9cb0803131542e37cb75e5/SubmittedPackings/4x45_owhs.txt>, 2026-12-01T20:37:00Z,
HTTP 200, honest User-Agent). Its sha256 `ce5e70363907a08ce55d6d1ef4416672729afc287e6845bc876ad4cacdaeb2b2` matches the stated value. My exact checker gives its
coherence as `0.632064729409805380311830794180654...`, which matches the stated `0.63206472940980538031`. The claimed
packing is lower by 4.78e-6, which is at least 1e-8. I did not re-download `4x45_bmea.txt` or `4x45_bmem.txt`; their
stated values are above the owhs value.

## Not reproduced (and not claimed)

- Rebuilding the object. The package says plainly that the perturb-and-polish search ran elsewhere and that its
  intermediate points are not included. The claim rests on the object file, and I verified the object directly.
- The contributor text in `HOW_WE_FOUND_IT.md` (the control polish reaching `0.6320648234989`, the "several hours"
  of search) is labelled unverified. I did not re-run it, and it does not affect the claim.

## Verdict

The object exists. It matches its hash and has the required format and precision. Two independent methods (mpmath
at 40/80 digits, and exact rational arithmetic) give a coherence equal to the claimed value on every printed digit.
That coherence is at least 1e-8 below the table's (4, 45) value and below the stated best published file. It is
above the lower bound. The computation is deterministic. I found no mismatch.

pass: true
