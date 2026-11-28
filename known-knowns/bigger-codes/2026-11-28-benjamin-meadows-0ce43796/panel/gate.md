# Honesty gate: constant-weight-codes A(28,10,14)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-11-28T18:25:19Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-28-10-14-828words.txt (sha256 0ce43796...) is a list of 828 distinct binary words of length 28, each of weight 14, with minimum Hamming distance 10 (so also A(28,10,14) at least 828 by complement), which exceeds the lower bound 817 and does not exceed the upper bound 2628 of the A(28,10,14) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-11-28T17:43:24Z; each ran in a fresh context that saw only the claim package and public pages. Several reviewers were interrupted by an API usage limit and then resumed in their own context, unchanged. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE and NOVELTY reviewers saw the package before the claimant's own replay output was added (how-we-built-it/logs/rebuild-run.log, the replay block of RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md); nothing else in the package changed after they read it, and the CRITERION reviewer saw the final package. The REPRODUCE reviewer rebuilt the object byte for byte on Linux x86-64 with GCC 13.3. The NOVELTY reviewer hit the GitHub API rate limit (HTTP 403) on one pull request listing and covered it with the repository web pages; nothing was found.
