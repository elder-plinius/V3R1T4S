# Pre-registration

Written when the package was built, after the search. The search was not run under a V3R1T4S charter, so there
was no pre-registration before it; this file records the criterion the claim is judged by, which was fixed in
advance by the bank entry `constant-weight-codes` and needs no statistic or null design.

- criterion: an explicit list of M distinct binary words of length 63 and weight 5, pairwise Hamming
  distance >= 4, with M strictly greater than the lower bound of the A(63,4,5) cell in the live table
  (115322 at the fetch in `the-record-we-beat/RECORD.md`) and than any published value for the cell, and
  M <= the upper bound 119133 (Johnson bound; this list of the table gives lower bounds only).
- check: exhaustive (`verify-it-yourself/check_cw.py`), deterministic; no sampling, no threshold.
- null test: not applicable (deterministic check of an explicit object, category record-tables).
