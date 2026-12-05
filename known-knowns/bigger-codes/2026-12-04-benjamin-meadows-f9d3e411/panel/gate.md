# Honesty gate: constant-weight-codes A(22,4,7)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-04T14:07:42Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-22-4-7-8348words.txt (sha256 f9d3e411...) is a list of 8348 distinct binary words of length 22, each of weight 7, with minimum Hamming distance 4 (so also A(22,4,15) at least 8348 by complement), which exceeds the lower bound 8338 of the A(22,4,7) cell as recorded in RECORD.md from the table fetched at 2026-12-04T13:38:53Z and does not exceed the Johnson bound 10032.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-04T13:38:53Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under GCC 14.2 on Linux x86-64 and found every improvement line of the original logs reproduced by the replay. The NOVELTY reviewer noted that the codes for A(23,4,7) and A(23,4,8) are not hosted, so their best shortening could not be measured; the largest value it found from neighbouring codes was 6161. The CRITERION reviewer noted that README.md records the comparison with Echols and Lysenstoen but not its own check of newer arXiv papers, which found no value for this cell.
