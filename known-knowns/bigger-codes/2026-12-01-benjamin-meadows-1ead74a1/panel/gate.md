# Honesty gate: constant-weight-codes A(22,10,9)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-01T03:43:49Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-22-10-9-36words.txt (sha256 1ead74a1...) is a list of 36 distinct binary words of length 22, each of weight 9, with minimum Hamming distance 10 (so also A(22,10,13) at least 36 by complement), which exceeds the lower bound 35 and does not exceed the upper bound 51 of the A(22,10,9) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-01T03:19:18Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under Apple clang on arm64; the claimant's replay ran on the same platform. Some unauthenticated GitHub API requests made by the NOVELTY reviewer were refused (HTTP 403, rate limit) and not retried; GitHub search covered them, and nothing was found.
