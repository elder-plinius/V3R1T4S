# Honesty gate: constant-weight-codes A(26,8,9)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-03T23:50:58Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-26-8-9-891words.txt (sha256 2246f80f...) is a list of 891 distinct binary words of length 26, each of weight 9, with minimum Hamming distance 8 (so also A(26,8,17) at least 891 by complement), which exceeds the lower bound 890 and does not exceed the upper bound 1901 of the A(26,8,9) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-03T22:54:37Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under GCC 14.2 on Linux x86-64. The CRITERION reviewer noted that the replay took about 2.8 times the original CPU time on that shared machine, against README.md's estimate of roughly the original time.
