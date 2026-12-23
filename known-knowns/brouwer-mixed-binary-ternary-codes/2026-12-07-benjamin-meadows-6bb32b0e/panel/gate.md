# Honesty gate: brouwer-mixed-binary-ternary-codes N(5,9,7)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-07T20:57:01Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/N-5-9-7-78words.txt (sha256 6bb32b0e...) is a list of 78 distinct words, each with 5 binary places followed by 9 ternary places, with minimum Hamming distance 7, which exceeds the lower bound 73 and does not exceed the upper bound 174 of the N(5,9,7) cell as recorded in RECORD.md from the table fetched at 2026-12-07T20:43:32Z.
conditions: all three reviewers re-fetched the mixed binary/ternary table and found the page byte-identical to the claimant's fetch at 2026-12-07T20:43:32Z (cell 73-174); each ran in a fresh context that saw only the claim package and public pages. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under gcc 14.2.0 on Linux x86-64 and found with its own code that the object is a union of 7 orbits of the stated group of order 12. The NOVELTY reviewer found at most 58 in one step from neighbouring cells, the older 69 and the table's 73, and nothing at or above 78 in 2025-2026 arXiv papers or the repository; the 2011 forum post timed out and GitHub code search answered 401, and neither was retried. The code is to be sent to A. E. Brouwer after this claim is reviewed and is not yet in his table.
