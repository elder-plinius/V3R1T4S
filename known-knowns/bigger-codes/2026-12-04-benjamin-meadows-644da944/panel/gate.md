# Honesty gate: constant-weight-codes A(25,4,6)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-04T14:07:42Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-25-4-6-7891words.txt (sha256 644da944...) is a list of 7891 distinct binary words of length 25, each of weight 6, with minimum Hamming distance 4 (so also A(25,4,19) at least 7891 by complement), which exceeds the lower bound 7800 of the A(25,4,6) cell as recorded in RECORD.md from the table fetched at 2026-12-04T13:38:53Z and does not exceed the Johnson bound 8379.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-04T13:38:53Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under GCC 14.2 on Linux x86-64 and found every improvement line of the original logs reproduced by the replay. The CRITERION and NOVELTY reviewers noted that README.md did not cite arXiv:2611.24958 (Peter Rafat Adel Iskandar), which gives 7800 for this cell; README.md was amended after the review to cite it in 'Compared to' and 'Credits', with no other change to the claim. The NOVELTY reviewer found at most 7084 words from hosted neighbouring codes and at most 7799 from shortening reconstructed partition codes for length 26.
