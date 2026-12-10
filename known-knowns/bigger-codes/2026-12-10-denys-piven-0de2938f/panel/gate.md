# Honesty gate: constant-weight-codes A(31,8,6)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-10T22:06:57Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-31-8-6-165words.txt (sha256 0de2938f...) is a list of 165 distinct binary words of length 31, each of weight 6, with minimum Hamming distance 8 (so also A(31,8,25) at least 165 by complement), which exceeds the lower bound 161 and does not exceed the upper bound 217 of the A(31,8,6) cell as recorded in RECORD.md from the table fetched at 2026-12-10T21:29:22Z.
conditions: each reviewer ran in a fresh context that saw only the claim package and public pages; the NOVELTY and CRITERION reviewers re-fetched the table and found the cell identical to RECORD.md; the REPRODUCE and CRITERION reviewers each checked all 13,530 pairs of the object with their own C checker (minimum distance 8); the REPRODUCE reviewer ran run_checks.sh from a clean copy (PASS, no bytecode cache written) and saw two corrupted copies rejected; the REPRODUCE reviewer re-derived the shared-word count (122) against the fetched start code and smoke-tested this package's hunt3.c for 30 s on this cell from the start code (valid output); the upper bound is the one printed in the cell; byte-for-byte reproduction is not possible because the search stops on wall-clock time; arXiv coverage as stated in novelty.md and criterion.md (abstracts and HTML text, no PDFs); no independent value at or above M for this cell was found. SHA256SUMS was written after the panel files, over the files in the folder. The code is to be sent to A. E. Brouwer and is not yet in his table.
