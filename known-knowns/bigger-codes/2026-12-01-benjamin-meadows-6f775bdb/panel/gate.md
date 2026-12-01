# Honesty gate: constant-weight-codes A(31,10,9)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-01T03:43:49Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-31-10-9-234words.txt (sha256 6f775bdb...) is a list of 234 distinct binary words of length 31, each of weight 9, with minimum Hamming distance 10 (so also A(31,10,22) at least 234 by complement), which exceeds the lower bound 232 and does not exceed the upper bound 822 of the A(31,10,9) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-01T03:19:18Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under Apple clang on arm64; the claimant's replay ran on the same platform. The NOVELTY reviewer's Semantic Scholar citation lookup (HTTP 429) and one GitHub pull request listing page (HTTP 403, rate limit) were refused and not retried; date-sorted arXiv searches and GitHub search covered them, and nothing was found.
