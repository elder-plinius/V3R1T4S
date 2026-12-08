# Honesty gate: brouwer-mixed-binary-ternary-codes N(4,10,7)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-08T19:36:08Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/N-4-10-7-108words.txt (sha256 5bced371...) is a list of 108 distinct words, each with 4 binary places followed by 10 ternary places, with minimum Hamming distance 7, which exceeds the lower bound 86 and does not exceed the upper bound 224 of the N(4,10,7) cell as recorded in RECORD.md from the table fetched at 2026-12-08T18:16:25Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-08T18:16:25Z (cell 86-224); each ran in a fresh context that saw only the claim package and public pages. The REPRODUCE reviewer checked the object with its own code, rebuilt it byte for byte with how-we-built-it/rebuild.sh on a Linux x86-64 machine (gcc 14.2.0, Python 3.13.5 with numpy 2.5.5 and networkx 3.7), with every intermediate sha256 matching, and confirmed the step statements of README.md with its own code. The NOVELTY reviewer found no value at or above 108 in the table, its notes, values derived from neighbouring cells, arXiv or the V3R1T4S repository and pull requests (the forum post linked from the page's note did not answer and was not retried). The CRITERION reviewer checked the bank criterion word by word with its own all-pairs check and an arXiv search on the day. The code is to be sent to A. E. Brouwer after this claim is reviewed and is not yet in his table.
