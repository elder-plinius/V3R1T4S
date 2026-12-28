# Retrospective note: Sutton-Chen p2 audit

Written (UTC): 2026-12-28T23:39:53Z

This note was written after the audit results were known. It is retrospective and does not replace or amend
`how-we-built-it/PREREG.md`, which remains unchanged (sha256
6e80bce561ca263d7bed5143978f67d8ff2bbe856e7b216db9a2668abf319854).

## Limits of the preregistration

`PREREG.md` was frozen before the search, mainly for the search for lower cluster minima. Its section 3 also
planned a calibration and p2 audit: verifying energy reproduction and re-polishing all 3 x 78 = 234 posted CCD point
files. Its stated success criterion, however, is the one for a new minimum.

The frozen preregistration does not quote the p2 criterion, does not record the p2 threshold of 1e-3 for a polished
drop, and does not say how to read files containing several blocks or which parameters to use when a file header
disagrees with its variant directory. It also has no `null_test` declaration. These p2 details, including the
block-1 reading rule, were specified only later, after the first audit had shown discrepant files. The initial
calibration used the parameters in each file's own header.

The numerical thresholds themselves were fixed in advance by the published target,
`known-unknowns/packings-physics/ccd-sutton-chen-clusters.md`:

> - **p2:** Audit: re-polish all 3 x 78 posted point files and report any whose posted energy is not reproduced within 1e-4 or whose polished energy drops by > 1e-3.

## Reading rules used for the submitted audit

- Split each file into consecutive blocks of N + 1 non-blank lines: one parameter line followed by N coordinate
  lines. Reproduction of the posted energy is judged on block 1, because the CCD pages describe a point file as a
  parameter line followed by the coordinates of the structure.
- Use the true Doye-Wales 1998 parameters of the variant directory, not the parameters recorded in the file header.
- Report a file as not reproduced when the absolute difference between its block-1 energy and its table energy is
  greater than 1e-4. The original preregistration described reproduction as `< 1e-4`; no posted file lies on the
  boundary.
- Polish every block. A polished drop is measured against the table energy, not against the starting energy of the
  file: report a drop when the lowest polished energy reached from any block is more than 1e-3 below the table energy.
- Checker: `verify-it-yourself/sc_p2_verify.c`, with the cross-check `verify-it-yourself/crosscheck_py.py`, run by
  `sh verify-it-yourself/run_checks.sh`.

NUMERICAL: under the block-1 reading, 9-6/points/23 and 10-8/points/21 do not reproduce their table energies within
1e-4, and no polished block ends more than 1e-3 below its table energy. If any block of a file were allowed to count,
only 9-6/points/23 would fail the reproduction test, because blocks 6 to 8 of 10-8/points/21 reproduce its table
value. Measured against the starting energy of block 1, polishing those same two files lowers their energies by more
than 1e-3 and reaches the table value. Both files are already reported under the block-1 reading.

## Null test

null_test: not needed because this audit is a deterministic check of an explicit object against the published CCD tables and point files; every one of the 234 posted files is re-evaluated and re-polished, and there is no claim of beating chance.

No statistical null test was run for this audit. The negative controls in `verify-it-yourself/run_checks.sh` test
whether the checker rejects altered inputs and wrong parameters; they are not a statistical null test.
