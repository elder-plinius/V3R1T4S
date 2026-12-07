# Honesty gate: brouwer-mixed-binary-ternary-codes N(4,10,7)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-07T20:56:48Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/N-4-10-7-89words.txt (sha256 c1059f1e...) is a list of 89 distinct words, each with 4 binary places followed by 10 ternary places, with minimum Hamming distance 7, which exceeds the lower bound 86 and does not exceed the upper bound 224 of the N(4,10,7) cell as recorded in RECORD.md from the table fetched at 2026-12-07T20:43:32Z.
conditions: all three reviewers re-fetched the mixed binary/ternary table and found the page byte-identical to the claimant's fetch at 2026-12-07T20:43:32Z (cell 86-224); each ran in a fresh context that saw only the claim package and public pages. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under gcc 14.2.0 on Linux x86-64, with the search output equal line for line to logs/original-run.log, and found with its own code that the object is closed under the stated group of order 20 (7 orbits). The NOVELTY reviewer found at most 86 from neighbouring cells and nothing at or above 89 in the literature or the repository; the forum post behind the superseded bound 84 timed out and was not retried. The CRITERION reviewer noted that 7 of the 171 queued sweep runs in logs/family-sweep-jobs.txt are groups the stated group-file command does not write, and judged it not material. The code is to be sent to A. E. Brouwer after this claim is reviewed and is not yet in his table.
