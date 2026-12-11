# Honesty gate: constant-weight-codes A(49,6,6)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-11T09:24:56Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-49-6-6-10137words.txt (sha256 9316ad63...) is a list of 10137 distinct binary words of length 49, each of weight 6, with minimum Hamming distance 6 (so also A(49,6,43) at least 10137 by complement), which exceeds the lower bound 10135 and does not exceed the upper bound 13793 of the A(49,6,6) cell as recorded in RECORD.md from the table fetched at 2026-12-11T08:50:00Z.
conditions: each reviewer ran in a fresh context that saw only the claim package and public pages; the NOVELTY and CRITERION reviewers re-fetched the table and found the cell identical to RECORD.md; the REPRODUCE and CRITERION reviewers each checked all 51,374,316 pairs of the object with their own C checker (minimum distance 6); the REPRODUCE reviewer ran run_checks.sh from a clean copy (PASS, no bytecode cache written) and saw two corrupted copies rejected; the REPRODUCE reviewer re-derived the shared-word count (9838) against the fetched start code and smoke-tested this package's hunt3.c for 30 s on this cell from the start code (result in reproduce.md); the upper bound is the one printed in the cell; byte-for-byte reproduction is not possible because the search stops on wall-clock time; arXiv coverage as stated in novelty.md and criterion.md (abstracts and HTML text, no PDFs); no independent value at or above M for this cell was found. SHA256SUMS was written after the panel files, over the files in the folder. The code is to be sent to A. E. Brouwer and is not yet in his table.
