# Honesty gate: constant-weight-codes A(27,12,11)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-03T23:30:15Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-27-12-11-58words.txt (sha256 47d9f67c...) is a list of 58 distinct binary words of length 27, each of weight 11, with minimum Hamming distance 12 (so also A(27,12,16) at least 58 by complement), which exceeds the lower bound 54 and does not exceed the upper bound 90 of the A(27,12,11) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-03T22:54:37Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under Apple clang on arm64; the claimant's replay ran under g++ 14.2 on Linux x86-64. The NOVELTY reviewer was asked for extra scrutiny because of the margin (4 words) and found at most 51 words from derived codes.
