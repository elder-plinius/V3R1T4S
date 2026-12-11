# Honesty gate: constant-weight-codes A(30,6,6)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-11T09:24:23Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-30-6-6-1321words.txt (sha256 a0c5fa6d...) is a list of 1321 distinct binary words of length 30, each of weight 6, with minimum Hamming distance 6 (so also A(30,6,24) at least 1321 by complement), which exceeds the lower bound 1319 and does not exceed the upper bound 1820 of the A(30,6,6) cell as recorded in RECORD.md from the table fetched at 2026-12-11T08:50:00Z.
conditions: each reviewer ran in a fresh context that saw only the claim package and public pages; the NOVELTY and CRITERION reviewers re-fetched the table and found the cell identical to RECORD.md; the REPRODUCE and CRITERION reviewers each checked all 871,860 pairs of the object with their own C checker (minimum distance 6); the REPRODUCE reviewer ran run_checks.sh from a clean copy (PASS, no bytecode cache written) and saw two corrupted copies rejected; the REPRODUCE reviewer re-derived the shared-word count (1181) against the fetched start code and smoke-tested this package's hunt3.c for 30 s on this cell from the start code (result in reproduce.md); the upper bound is the one printed in the cell; byte-for-byte reproduction is not possible because the search stops on wall-clock time; arXiv coverage as stated in novelty.md and criterion.md (abstracts and HTML text, no PDFs); no independent value at or above M for this cell was found. SHA256SUMS was written after the panel files, over the files in the folder. The code is to be sent to A. E. Brouwer and is not yet in his table.
