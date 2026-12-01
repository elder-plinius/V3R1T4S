# Honesty gate: constant-weight-codes A(26,8,11)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-01T05:48:05Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-26-8-11-2049words.txt (sha256 2c8a4f9d...) is a list of 2049 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 8 (so also A(26,8,15) at least 2049 by complement), which exceeds the lower bound 2044 and does not exceed the upper bound 5208 of the A(26,8,11) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-01T03:19:18Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The NOVELTY reviewer saw the package before the claimant's own replay output was added (how-we-built-it/logs/rebuild-run.log, the replay block of RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md); nothing else in the package changed after it read it, and the REPRODUCE and CRITERION reviewers saw the final package. The REPRODUCE reviewer replayed all five runs on Linux x86-64 with GCC 13.3 and rebuilt the object byte for byte. The NOVELTY reviewer found 2044 in the table, 2042 in Echols' paper and repository, 2037 in a polished value noted in the table, and 2030 in Rosin's paper, none of which the README names other than the table and Echols. The CRITERION reviewer ran one read-only `git status`, outside its brief; it changed nothing and is recorded in its verdict.
