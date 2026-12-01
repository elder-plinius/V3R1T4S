# Honesty gate: constant-weight-codes A(26,12,11)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-01T03:43:49Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-26-12-11-42words.txt (sha256 af5f19db...) is a list of 42 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 12 (so also A(26,12,15) at least 42 by complement), which exceeds the lower bound 41 and does not exceed the upper bound 66 of the A(26,12,11) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-01T03:19:18Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under Apple clang on arm64; the claimant's replay ran on the same platform. Some unauthenticated GitHub API requests made by the NOVELTY reviewer were refused (HTTP 403, rate limit) and not retried; GitHub search covered them, and nothing was found. The CRITERION reviewer noted that the table shows the lower bound 41 with a yellow background, which the page defines as a lower bound first given in the table itself; the Credits line credits A. E. Brouwer's table.
