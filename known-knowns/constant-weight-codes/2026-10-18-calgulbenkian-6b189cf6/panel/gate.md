# Honesty gate (constant-weight-codes)

status: CONFIRMED_PARTIAL
confirmed_scope: The exact rational Delsarte dual certificate in object/cert_A35_12_12.json proves A(35,12,12) <= 2777, which is strictly below the table-implied upper bound 3161 (margin 384; the live cell prints no upper bound) as of the Andw.html page with sha256 15b15c8d...3349 fetched 2026-10-18; it is an upper-bound certificate only (enumerated partial win p2 under the PR #350 table-implied reading) and says nothing about any lower bound or code.

## Gate notes
- Object: object/cert_A35_12_12.json, sha256 6b189cf6925d08bb3dd11e8632ce2a83f5f3782c233794de9734936f74b0373b.
- Panel verdicts: reproduce `pass: true`, novelty `pass: true`, criterion `pass: true`.
- confirmed_scope is the criterion skeptic's sentence, quoted word for word.
- The three skeptics are Claude Code general-purpose subagents, each started fresh and given only the package folder; the object's builder (Gemini, Argon) is a different model family from every skeptic.
- Partial win p2 only: an exact rational Delsarte LP dual certificate (pure Delsarte, no table inputs) proving an upper bound; no code and no lower bound is claimed. One cell per claim.
- The live cell prints no upper bound (the page: "For n > 28 unmarked upper bounds are from the Johnson bound"). The bar used is the table-implied bound (printed bounds, merged V3R1T4S bounds and both Johnson rules applied recursively), per the maintainer's ruling that a bound implied by other bounds through a standard propagation rule is not a separate record; novelty and criterion each recomputed it independently and the claim is strictly below it.
- Reproduce: own exact Fraction checker (Eberlein eigenvalues, orthogonality self-test, dual feasibility at every Johnson distance, floor of the objective), plus an exact simplex showing the certificate objective is the LP optimum.
- The certificate JSON carries the author's own bookkeeping fields (for example table_upper_bound, table_cell_as_printed); they are not part of the claim and some are stale; the README uses the panel's values.
- No downgrade triggers found.
- Edited 2026-11-28 at the maintainer's request on the pull request: README.md now says that the certificate JSON field table_cell_as_printed is wrong (the live cell prints only the lower bound 664) and that its table_upper_bound 3161 is the table-implied Johnson bound, and row 19 of how-we-built-it/RESULTS.md is corrected the same way; a pull request number in the bar bullet above was reworded. Verdicts, numbers, the object and the confirmed_scope sentence are unchanged.
