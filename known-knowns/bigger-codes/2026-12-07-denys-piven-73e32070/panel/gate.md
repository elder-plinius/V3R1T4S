# Honesty gate: constant-weight-codes A(26,6,11)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-07T20:38:07Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-26-6-11-12544words.txt (sha256 73e32070...) is a list of 12544 distinct binary words of length 26, each of weight 11, with minimum Hamming distance 6 (so also A(26,6,15) at least 12544 by complement), which exceeds the lower bound 12504 and does not exceed the upper bound 42017 of the A(26,6,11) cell as recorded in RECORD.md from the table fetched at 2026-12-07T20:27:55Z.
conditions: the NOVELTY and CRITERION reviewers re-fetched the table at 2026-12-07T20:32 UTC and found the page byte-identical to the claimant's fetch at 2026-12-07T20:27:55Z; each reviewer ran in a fresh context that saw only the claim package and public pages. The REPRODUCE reviewer confirmed the lineage from the hosted 12504 code (11817 shared words, 001F003F addable), the maximality of the object (0 of 7,726,160 weight-11 words addable) and ran a short smoke test of the search (12505 -> 12506, valid); byte-for-byte reproduction is not possible because the local search stops on wall-clock time. The arXiv clause was checked on abstract and HTML text of the named papers; none gives a value for this cell. Minor, not material: the header comment of how-we-built-it/mis2.c still says "weight-15" from an earlier use; logs are included for the two chains in the object's lineage only. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table.
