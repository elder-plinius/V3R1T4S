# Honesty gate: constant-weight-codes A(29,12,13)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-11-28T18:57:18Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-29-12-13-154words.txt (sha256 ce5f62f7...) is a list of 154 distinct binary words of length 29, each of weight 13, with minimum Hamming distance 12 (so also A(29,12,16) at least 154 by complement), which exceeds the lower bound 153 and does not exceed the upper bound 441 of the A(29,12,13) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-11-28T17:43:24Z; each ran in a fresh context that saw only the claim package and public pages. Several reviewers were interrupted by an API usage limit and then resumed in their own context, unchanged. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE and NOVELTY reviewers saw the package before the claimant's own replay output was added (how-we-built-it/logs/rebuild-run.log, the replay block of RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md); nothing else in the package changed after they read it, and the CRITERION reviewer saw the final package. The REPRODUCE reviewer replayed the single run (seed 3002, 401082356 steps) on Linux x86-64 with GCC 13.3 from the hosted 153-word code and rebuilt the object byte for byte. The header line of the pool's own result file for this code names a different parent run; the replay from the hosted code settles the lineage stated in the package.
