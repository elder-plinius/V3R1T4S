# How it was built: the code and the exact commands

These are the programs that produced the result. **Most of them are shipped byte-identical to
the versions that ran, and two are not**, because they were written after the results were seen
and say so:

- `extrapolate_disjoint_2026-12-03.py`, which differs from the 12-02 file in one constant, the
  margin; and
- `measure_overclaims_2026-12-03.py`, which measures what competing designs license and get
  right and claims no decimals of its own.

The standing rule for this run is that a program written or changed after its results are seen
becomes a **new dated file** rather than an edit to the file that ran, and the earlier file ships
unedited beside it. Both of those files carry their date, both are declared in their docstrings,
and `../RUN_IT_YOURSELF.md` section 3 gives an AST check for the one-constant claim. Everything
else here ran as shipped, and where one of them prints something wrong that is noted rather than
corrected. An earlier version of this page opened by saying nothing here was edited after the
results were seen, which was not true of those two files.

Unlike `verify-it-yourself/`, this code is **not** standard-library only.

## Requirements

```
python-flint >= 0.6     # Arb balls (arb) and exact integers/polynomials (fmpz, fmpz_poly)
mpmath >= 1.3           # the Remez solve
```

Python 3.11 was used. Nothing else is needed, and nothing is downloaded at run time. All seven
extrapolators, the survey and all three measurement programs need **only the standard library**;
`python-flint` and `mpmath` are needed only to rebuild certificates.

## The files

| file | what it does |
|---|---|
| `remez.py`, `remez2.py`, `remez3.py` | the Remez exchange algorithm in the shifted Chebyshev basis, and the seed/warm-start machinery. `remez3` imports from the other two. |
| `remez4.py` | the solver actually used: `remez3`'s algorithm step for step, with the per-call tables removed and the Chebyshev evaluation done on the unit circle. Produces the same rows faster. |
| `certify_extrema_v2.py` | turns one solved row into a certificate: the de la Vallee Poussin lower bound, and the upper bound by Descartes root count plus a Taylor bound on each critical value. Also holds the exact-integer (`fmpz`) re-check. Its self-test includes a point string written with an Arabic-Indic digit, which the parser must refuse; that is the one deliberately non-ASCII byte in this package. |
| `certify_ladder_v2.py` | drives the ladder: solve row `n`, certify it, re-prove it in exact integer arithmetic, write one JSON line per row. |
| `extrapolate_disjoint_2026-12-03c.py` | **the program that produced the claim.** Extrapolates to `1/n^2 = 0` in exact rational arithmetic over three **adjacent** pairs of disjoint ranges of `n`, then the three strict condition (c) witnesses and condition (b). Its code is identical to the 12-03 file: remove the module docstring from each and they parse to the same AST, and running both prints the same output byte for byte. It exists because the 12-03b docstring was wrong twice and both errors flattered the claim - it said **two** adjacent pairs license exactly 274 and contradict, where there are **eleven**, and it said condition (c) is untestable on designs that "already reach `n = 400`", where the boundary is a largest `n` above **333**. Declared as a post-results change; `../RUN_IT_YOURSELF.md` section 3 gives an AST check that verifies that nothing but prose moved. |
| `extrapolate_disjoint_2026-12-03b.py` | **superseded by the two corrections above, and kept unedited.** Also a prose-only correction, of three figures in the 12-03 docstring that had been measured against the superseded 276-decimal string: the enumeration counts are 907 and 0, not 935 and 16, and the threshold is "no **adjacent** pair licensing 275 or more", not "no pair licensing more than 279". Those three corrections stand. |
| `extrapolate_disjoint_2026-12-03.py` | **superseded.** The margin correction: identical to the 12-02 file in code except for one constant, `CLAIM_D = 274` in place of `CLAIM_D = 276`, because the margin was corrected from 3 to 5 after a reviewer refuted its justification. That one constant is the only code difference anywhere in the 12-01 to 12-03c series. Three figures in its docstring are measured against the 276-decimal string and are corrected in the 12-03b and 12-03c docstrings, not here. |
| `extrapolate_disjoint_2026-12-02.py` | **superseded by the margin correction.** Its code is identical to the 12-01 file: remove the module docstring from each and they parse to the same AST. Its docstring corrected two of the three false statements in the 12-01 one. |
| `extrapolate_disjoint_2026-12-01.py` | **the version that actually ran.** Its code is identical to the 12-02 file: remove the module docstring from each and they parse to the same AST, so they compute the same thing. **Three statements in its docstring are false** - that disjoint blocks "do not share a truncation error"; that the best pair confined to `n >= 96` licenses 269, with no cap stated; and that "essentially every parity split" overclaims. The first two are corrected in the 12-02 docstring, the third only in the 12-03 one, and all three are withdrawn in `../DESIGN_PROVENANCE.md` section 4. It is kept unedited because it is the code that produced the result. |
| `extrapolate_parity_2026-12-01.py` | **superseded.** Uses the parity split of `[96,333]` - which this code calls the *split-half* design - and that is where the figure 276 came from. It is no longer offered for condition (a). Two wrong lines in it, both about decimal 277, are described in `../RUN_IT_YOURSELF.md`. |
| `extrapolate_v2_certified.py` | the **superseded** extrapolator, which produced this target's earlier 247-decimal result - from a certificate set that stopped at `n = 200` and is not shipped. It does not use a fixed node design: it sweeps block sizes and offers whichever pair of equal-length disjoint blocks agrees furthest, so what it offers depends on the certificate set it is given. Kept byte-identical to the version that ran, with its known output defects described in `../RUN_IT_YOURSELF.md`. |
| `design_survey_2026-12-01d.py` | the design survey behind `../DESIGN_PROVENANCE.md` section 3: for every competing node design, how many decimals it *licenses* and how many it actually *gets right* against an external reference. Its docstring records the faults in the three earlier survey scripts it supersedes, which are not shipped. **Three lines of its output are out of date** and the document lists them: a stale `<- THE CLAIM` label, a superseded condition (c) block, and a closing paragraph that still prints a withdrawn "0 in 509 pairs" figure. It is not edited, for the reason given at the top of this page. |
| `measure_overclaims_2026-12-03c.py` | **the measurement program this package's documents quote.** Written after the results were seen, and declared. Its code differs from the 12-03 file only by the eleven rows added to its list of named designs - the eleven adjacent pairs that license exactly 274 and contradict the claim - and `../RUN_IT_YOURSELF.md` section 3 gives the check that proves that. **One line of its own output is wrong and is kept rather than fixed**: its closing paragraph still says the untestable designs are the ones "already reaching `n = 400`", while its own per-pair lines above correctly print the rows those designs would need, 411, 418, 428, 435 and 444. The wrong line is in code rather than in a docstring, so correcting it would have been a post-results change to the program itself; the docstring discloses it and points the reader at the per-pair lines. |
| `measure_overclaims_2026-12-03b.py` | **superseded, kept unedited.** The same program with two of the eleven rows added, from before the other nine were found. |
| `measure_overclaims_2026-12-03.py` | **written after the results were seen, and declared.** For each node design named in `../DESIGN_PROVENANCE.md` section 2 it prints what the design licenses, what it gets right against each of two references with the clipped figures marked as clipped, the overclaim, and the first decimal at which it contradicts the claim; then it re-derives the margin arithmetic `279 - (1 + 4) = 274`, and applies the claim's own `+20%` step to every contradicting design. It exists because two figures in that section were measured wrong by hand - once from a false transcription and once from a reference too short to score the pair - which is the argument for having the measurement in a program. Standard library only. |
| `PREREG.md` | the run's pre-registration, written before the results. It pre-registered the **contiguous halves** `96-214 \| 215-333`, which license 247. This claim rests on neither that design nor the parity split that followed it, but on three pairs of disjoint ranges chosen later; `../DESIGN_PROVENANCE.md` sections 1 and 2 are the disclosure of that difference. An earlier version of this row said the pre-registration differed from "the split-half design behind this claim", which was true of an earlier draft of the claim and is not true of this one. |
| `PREREG_extension_2026-12-01.md` | a second pre-registration, for an attempt to extend the certified ladder past `n = 400`. It is here because it is where the margin rule `MARGIN = 1 + M` was fixed in writing. Read `../DESIGN_PROVENANCE.md` section 2 for exactly how much that establishes and what one superseded sentence in it means. |
| `RESULT_extension_2026-12-02.md` | the outcome of that pre-registration: **rejected**, reported as a failure. The ladder did reach `n = 486` and every new row passed, but the pre-registered acceptance condition 3 failed, and the file records the measured reason rather than looking for a design, cap or margin that would have passed. It is shipped because a pre-registration whose result is not published is worth nothing. |

## Rebuilding the certificates

```sh
mkdir -p out
python3 certify_ladder_v2.py 1-4 120 0 - --solver=remez4 --certs=out/recheck.jsonl
```

Arguments: the row set (`1-4`, or `2,17,150`), the mpmath working digits, an Arb precision
override (`0` for the default), a row cache (`-` for none, so it solves cold), and where to
write certificates.

Expected: exit 0, and `E_1` printed as a zero-width bracket to 70 decimals,
`[0.12500...000, 0.12500...000]` - that is `E_2(|x|) = 1/8`, the value
known in closed form, and it is the anchor that catches an indexing slip. Under a minute.

**`--solver=remez4` is not the default.** The default is `remez3`, and the shipped rows record
`"solver": "remez4"`. Pass the flag or the rebuilt rows will not match.

The full ladder at the shipped precision:

```sh
python3 certify_ladder_v2.py 1-400 450 0 - --solver=remez4 --certs=out/full.jsonl
```

**Measured cost: about 33 hours single-process**, or about 12 hours split across 7 worker
processes on an 8-core laptop. The measured speedup on 7 workers is only **2.8x**: every
worker holds 97-98% of a core, so the limit is memory bandwidth, not CPU. Splitting the row
range across processes and concatenating the certificate files is how the shipped set was
built; a row cache covering `1..k` lets a worker start at `k+1` without re-solving.

The cost law, fitted on rows timed with nothing else running, is
`3.951e-06 * n^3.270` seconds, with 1.3% mean absolute residual. Fits measured under load give
exponents from 3.3 to 4.5 and ten times the residual - the scatter is contention, not physics.

## Reproducing the digits

```sh
python3 extrapolate_disjoint_2026-12-03.py <certificates.jsonl> <published b-file>
```

It reads only `n`, `L_man_exp` and `U_man_exp` from each row, which is why
`object/certs_bounds_1-400_dps450.jsonl` - 0.55 MB, no coefficients or points - reproduces the
claim exactly. One run prints the three condition (a) pairs, the three strict condition (c)
witnesses, condition (b), the superseded parity route for comparison, and the claimed digits.
`../RUN_IT_YOURSELF.md` section 3 gives the exact command, including how to build the b-file
argument from the extracted cell, and the output to expect line by line.

To reproduce the design survey behind `../DESIGN_PROVENANCE.md` section 3:

```sh
python3 design_survey_2026-12-01d.py <certificates.jsonl> <claimed digits file>
```

Both arguments are required; without them it exits with `IndexError`. The table in section 3 of
that document comes from this one run, including its last column, which is computed against
whichever claimed-digits file you pass. Read its `OVERCLAIM` column: it is what the superseded
survey scripts lacked, and it is what turns "how many decimals a design licenses" into "how many
it actually gets right".

To reproduce the overclaim figures and the margin arithmetic of section 2:

```sh
python3 measure_overclaims_2026-12-03.py <certificates.jsonl> <claimed digits file>
```

**Several figures quoted in `../DESIGN_PROVENANCE.md` are not produced by any program shipped
here** - two randomisation counts, an exhaustive 1,126,409-pair enumeration, a 16,950-pair
search, and a correlation coefficient. That document lists all of them in its opening paragraph
and repeats the warning wherever one is used. They were measured by reviewers with their own
implementations. Nothing in the claimed value depends on them; they bear on the size of a
voluntary margin and on why the node design is the kind it is.

## What is deliberately absent

The 177 MB file of full certificates for all 400 rows. `object/CERTIFICATES.md` gives its size
and sha256, the three tiers that are shipped instead, and the two honest routes to the full
set. The 1 MB per-file and 50 MB per-package limits in `kit/SUBMIT.md` cannot be met by
compressing it: the content is ASCII decimal digits and `xz -6` reaches only 2.29x, measured,
putting the floor near 77 MB.
