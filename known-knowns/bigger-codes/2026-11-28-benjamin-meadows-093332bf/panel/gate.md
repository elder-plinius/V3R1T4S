# Honesty gate: constant-weight-codes A(30,10,13)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-11-28T18:25:19Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-30-10-13-945words.txt (sha256 093332bf...) is a list of 945 distinct binary words of length 30, each of weight 13, with minimum Hamming distance 10 (so also A(30,10,17) at least 945 by complement), which exceeds the lower bound 941 and does not exceed the upper bound 6724 of the A(30,10,13) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-11-28T17:43:24Z; each ran in a fresh context that saw only the claim package and public pages. Several reviewers were interrupted by an API usage limit and then resumed in their own context, unchanged. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte under Apple clang on arm64. The NOVELTY reviewer's Semantic Scholar (HTTP 429) and GitHub pull request listing (HTTP 403) requests were refused and not retried; other searches covered both, and nothing was found.
