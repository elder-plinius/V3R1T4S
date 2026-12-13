# Honesty gate: constant-weight-codes A(27,8,12)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-04T06:33:53Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-27-8-12-3400words.txt (sha256 ffb0a04d...) is a list of 3400 distinct binary words of length 27, each of weight 12, with minimum Hamming distance 8 (so also A(27,8,15) at least 3400 by complement), which exceeds the lower bound 3393 and does not exceed the upper bound 10460 of the A(27,8,12) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-03T22:54:37Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under GCC 14.2 on Linux x86-64; the replay took 11397 CPU seconds in total, about three times the 3776 s that README.md gives as the rebuild time, and its largest step used 2224.6 of the 3600 CPU seconds rebuild.sh allows per step.
2026-12-06: The remark above on README.md (rebuild time) refers to its first version; it was fixed in the 2026-12-05 update of README.md.
