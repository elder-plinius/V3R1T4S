# Honesty gate: constant-weight-codes A(24,10,10)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-01T03:43:49Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-24-10-10-76words.txt (sha256 9cdd0ee3...) is a list of 76 distinct binary words of length 24, each of weight 10, with minimum Hamming distance 10 (so also A(24,10,14) at least 76 by complement), which exceeds the lower bound 72 and does not exceed the upper bound 170 of the A(24,10,10) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-01T03:19:18Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under Apple clang on arm64; the claimant's replay ran on the same platform. Some unauthenticated GitHub API requests made by the NOVELTY reviewer were refused (HTTP 403, rate limit) and not retried; GitHub search covered them, and nothing was found. The NOVELTY reviewer was asked for extra scrutiny because of the margin (4 words): published constructions, other online tables, recent arXiv papers and the derived-code closure (one or two steps) gave at most 72.
