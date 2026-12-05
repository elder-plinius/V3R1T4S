# Honesty gate: constant-weight-codes A(29,10,10)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-04T01:47:24Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-29-10-10-272words.txt (sha256 aac23c53...) is a list of 272 distinct binary words of length 29, each of weight 10, with minimum Hamming distance 10 (so also A(29,10,19) at least 272 by complement), which exceeds the lower bound 266 and does not exceed the upper bound 1090 of the A(29,10,10) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-03T22:54:37Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under GCC 14.2 on Linux x86-64. The NOVELTY reviewer was asked for extra scrutiny because of the margin (6 words) and found at most 252 words from derived codes.
