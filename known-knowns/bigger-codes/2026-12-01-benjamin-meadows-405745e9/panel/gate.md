# Honesty gate: constant-weight-codes A(21,6,7)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-01T06:20:29Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-21-6-7-571words.txt (sha256 405745e9...) is a list of 571 distinct binary words of length 21, each of weight 7, with minimum Hamming distance 6 (so also A(21,6,14) at least 571 by complement), which exceeds the lower bound 570 and does not exceed the upper bound 828 of the A(21,6,7) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:19:18Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-01T03:19:18Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The NOVELTY reviewer saw the package before the claimant's own replay output was added (how-we-built-it/logs/rebuild-run.log, the replay block of RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md); nothing else in the package changed after it read it, and the REPRODUCE and CRITERION reviewers saw the final package. The REPRODUCE reviewer rebuilt the object byte for byte on Linux x86-64 with GCC 13.3. The best code derivable from hosted neighbouring codes is the table's own 570 (the A(22,6,7) code shortened at coordinate 2). The NOVELTY reviewer's GitHub REST pull request listing was refused (HTTP 403, rate limit) and not retried; the repository's pull request search pages covered it, and nothing was found.
