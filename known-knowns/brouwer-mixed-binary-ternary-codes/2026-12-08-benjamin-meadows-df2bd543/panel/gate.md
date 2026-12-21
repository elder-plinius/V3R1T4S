# Honesty gate: brouwer-mixed-binary-ternary-codes N(2,12,8)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-08T16:22:04Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/N-2-12-8-76words.txt (sha256 df2bd543...) is a list of 76 distinct words, each with 2 binary places followed by 12 ternary places, with minimum Hamming distance 8, which exceeds the lower bound 75 and does not exceed the upper bound 134 of the N(2,12,8) cell as recorded in RECORD.md from the table fetched at 2026-12-08T15:53:28Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-08T15:53:28Z (cell 75-134); each ran in a fresh context that saw only the claim package and public pages. The REPRODUCE reviewer checked the object with its own code and rebuilt it byte for byte with how-we-built-it/rebuild.sh on macOS arm64 (Apple clang). The NOVELTY reviewer found no value at or above 76 in the table, its notes, arXiv or the V3R1T4S repository and pull requests. The CRITERION reviewer checked the bank criterion word by word with its own all-pairs check and an arXiv search on the day. A first round passed all three roles; minor wording notes were fixed before the second round. The REPRODUCE and CRITERION verdicts here are from a second round on the final wording of the package; the NOVELTY verdict is from the first round, which judged the same object and the same table cell, and the changes made after it are wording only. The code is to be sent to A. E. Brouwer after this claim is reviewed and is not yet in his table.
