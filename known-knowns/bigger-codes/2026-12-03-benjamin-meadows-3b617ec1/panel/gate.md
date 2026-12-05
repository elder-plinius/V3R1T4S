# Honesty gate: constant-weight-codes A(28,8,10)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-04T03:57:23Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-28-8-10-2175words.txt (sha256 3b617ec1...) is a list of 2175 distinct binary words of length 28, each of weight 10, with minimum Hamming distance 8 (so also A(28,8,18) at least 2175 by complement), which exceeds the lower bound 2167 and does not exceed the upper bound 7016 of the A(28,8,10) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-03T22:54:37Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under GCC 14.2 on Linux x86-64.
