# Honesty gate: constant-weight-codes A(24,4,5)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-11-28T19:19:38Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-24-4-5-1926words.txt (sha256 21c82892...) is a list of 1926 distinct binary words of length 24, each of weight 5, with minimum Hamming distance 4 (so also A(24,4,19) at least 1926 by complement), which exceeds the lower bound 1923 and does not exceed the upper bound 2011 of the A(24,4,5) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-11-28T17:43:24Z; each ran in a fresh context that saw only the claim package and public pages. Several reviewers were interrupted by an API usage limit and then resumed in their own context, unchanged. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE and NOVELTY reviewers saw the package before the claimant's own replay output was added (how-we-built-it/logs/rebuild-run.log, the replay block of RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md); nothing else in the package changed after they read it, and the CRITERION reviewer saw the final package. The REPRODUCE reviewer replayed all three runs on Linux x86-64 with GCC 13.3 and rebuilt the object byte for byte. The NOVELTY reviewer checked the Race zenodo record of 2026-11-25 (no value for this cell) and found at most 1904 words from hosted neighbouring codes.
