# Honesty gate: constant-weight-codes A(27,8,8)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-01T05:29:14Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-27-8-8-780words.txt (sha256 cfad0332...) is a list of 780 distinct binary words of length 27, each of weight 8, with minimum Hamming distance 8 (so also A(27,8,19) at least 780 by complement), which exceeds the lower bound 778 and does not exceed the upper bound 1252 of the A(27,8,8) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-01T03:19:18Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The NOVELTY reviewer saw the package before the claimant's own replay output was added (how-we-built-it/logs/rebuild-run.log, the replay block of RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md); nothing else in the package changed after it read it, and the REPRODUCE and CRITERION reviewers saw the final package. The REPRODUCE reviewer rebuilt the object byte for byte on Linux x86-64 with GCC 13.3. The start code (778 words, label Mea) is an earlier code by the same contributor, now in the table; an earlier claim of 778 in this repository (pull request 1261) was closed. The NOVELTY reviewer's Semantic Scholar (HTTP 429) and unauthenticated GitHub search (HTTP 403) requests were refused and not retried; an authenticated read-only search covered the pull requests, and nothing was found.
