# Honesty gate: constant-weight-codes A(30,10,10)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-04T01:50:54Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-30-10-10-377words.txt (sha256 657160c2...) is a list of 377 distinct binary words of length 30, each of weight 10, with minimum Hamming distance 10 (so also A(30,10,20) at least 377 by complement), which exceeds the lower bound 373 and does not exceed the upper bound 1569 of the A(30,10,10) cell as recorded in RECORD.md from the table fetched at 2026-12-03T22:54:37Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-03T22:54:37Z; each ran in a fresh context that saw only the claim package and public pages. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under GCC 14.2 on Linux x86-64; on that shared machine step 1 took 2751 of the 3600 CPU seconds rebuild.sh allows per step, so a replay on a slower machine may stop at that limit and print FAIL although the object is correct (raise the limit in rebuild.sh in that case). The NOVELTY reviewer's unauthenticated GitHub search requests were refused (HTTP 403, rate limit); it ran the pull-request check through an authenticated read-only GitHub search instead and found nothing for this cell.
