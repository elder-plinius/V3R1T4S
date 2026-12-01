# Honesty gate: constant-weight-codes A(23,6,11)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-01T05:15:26Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-23-6-11-3647words.txt (sha256 f003e26b...) is a list of 3647 distinct binary words of length 23, each of weight 11, with minimum Hamming distance 6 (so also A(23,6,12) at least 3647 by complement), which exceeds the lower bound 3646 and does not exceed the upper bound 7953 of the A(23,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-01T03:19:18Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The NOVELTY reviewer saw the package before the claimant's own replay output was added (how-we-built-it/logs/rebuild-run.log, the replay block of RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md); nothing else in the package changed after it read it, and the REPRODUCE and CRITERION reviewers saw the final package. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under Apple clang on arm64; the claimant's replay ran on Linux x86-64 with g++ 13.3. Some unauthenticated GitHub API requests made by the NOVELTY reviewer were refused (HTTP 403, rate limit) and not retried; GitHub search covered them, and nothing was found.
