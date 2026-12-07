# Pre-registration

Written when the package was built, after the search. The search was not run under a V3R1T4S charter, so there
was no pre-registration before it; this file records the criterion the claim is judged by, which was fixed
in advance by the bank entry `constant-weight-codes` and needs no statistic or null design.

- criterion: an explicit list of M distinct binary words of length 26 and weight 11, pairwise Hamming
  distance >= 6, with M strictly greater than the lower bound of the A(26,6,11) cell in the live table
  (12504 at the fetch in `the-record-we-beat/RECORD.md`) and than any published value for the cell, and
  M <= the upper bound 42017.
- check: exhaustive over all pairs (`verify-it-yourself/check_cw.py`), deterministic; no sampling, no threshold.
- null test: not applicable (deterministic check of an explicit object, category record-tables).
