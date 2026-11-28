# Honesty gate: constant-weight-codes A(29,4,5)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-11-28T18:25:19Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-29-4-5-4539words.txt (sha256 361549aa...) is a list of 4539 distinct binary words of length 29, each of weight 5, with minimum Hamming distance 4 (so also A(29,4,24) at least 4539 by complement), which exceeds the lower bound 4491 and does not exceed the upper bound 4750 of the A(29,4,5) cell as recorded in RECORD.md from the table fetched at 2026-11-28T17:43:24Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-11-28T17:43:24Z; each ran in a fresh context that saw only the claim package and public pages. Several reviewers were interrupted by an API usage limit and then resumed in their own context, unchanged. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte under Apple clang on arm64. After the panel, at the CRITERION reviewer's note, the Credits line for the table's lower bound gained the paper behind it (Peter Rafat Adel Iskandar, arXiv:2611.24958); the scope sentence is unchanged. The NOVELTY reviewer hit the GitHub API rate limit (HTTP 403) and covered the oldest 324 pull requests by search only (nothing found), and could not shorten the A(30,4,6) code (21931 words, not hosted): its average one-slice at a coordinate is 4386 words, below 4539, but the best coordinate was not computed.
