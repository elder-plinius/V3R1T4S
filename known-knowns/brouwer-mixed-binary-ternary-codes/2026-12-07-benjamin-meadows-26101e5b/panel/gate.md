# Honesty gate: brouwer-mixed-binary-ternary-codes N(10,4,5)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-07T20:56:48Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/N-10-4-5-244words.txt (sha256 26101e5b...) is a list of 244 distinct words, each with 10 binary places followed by 4 ternary places, with minimum Hamming distance 5, which exceeds the lower bound 235 and does not exceed the upper bound 390 of the N(10,4,5) cell as recorded in RECORD.md from the table fetched at 2026-12-07T20:43:32Z.
conditions: all three reviewers re-fetched the mixed binary/ternary table and found the page byte-identical to the claimant's fetch at 2026-12-07T20:43:32Z (cell 235-390); each ran in a fresh context that saw only the claim package and public pages. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under gcc 14.2.0 on Linux x86-64, with the search output equal to logs/original-run.log, and found with its own code that the object is closed under the stated group of order 6 (46 orbits). The NOVELTY reviewer found at most 212 from neighbouring cells, 234 as the 2011 forum record, and nothing at or above 244 in the literature or the repository. The code is to be sent to A. E. Brouwer after this claim is reviewed and is not yet in his table.
