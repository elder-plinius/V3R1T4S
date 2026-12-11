# Honesty gate: constant-weight-codes A(26,6,13)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-08T07:10:04Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-26-6-13-16378words.txt (sha256 ec82f3c2...) is a list of 16378 distinct binary words of length 26, each of weight 13, with minimum Hamming distance 6, which exceeds the lower bound 16254 and does not exceed the upper bound 61174 of the A(26,6,13) cell as recorded in RECORD.md from the table fetched at 2026-12-08T06:52:24Z.
conditions: each reviewer ran in a fresh context that saw only the claim packages and public pages; the NOVELTY and CRITERION reviewers re-fetched the table at 2026-12-08 07:01-07:02 UTC and found it byte-identical (sha256 828a8582...) to the claimant's fetch at 2026-12-08T06:52:24Z; the REPRODUCE reviewer recomputed the object with its own C checker, ran run_checks.sh from a clean copy (PASS), saw two corrupted copies rejected, re-derived the shared-word count against the fetched start code, and smoke-tested hunt.c (valid output, growth on A(26,6,13) in 60 s); byte-for-byte reproduction is not possible because the search stops on wall-clock time; arXiv coverage: abstract and HTML text of arXiv:2608.13906, 2607.19550 and newer constant weight code papers up to 2612.10234; no value at or above M for this cell; the shared-word count 13544 holds against the complemented start code (523 against the hosted file as read); after the panel the README and COMMANDS.md were corrected to say so, and the tautological complement clause was removed; object, size and sha256 unchanged. The code is to be sent to A. E. Brouwer and is not yet in his table.
