# Honesty gate: constant-weight-codes A(29,12,12)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-06T21:06:54Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/A-29-12-12-129words.txt (sha256 adb95fad...) is a list of 129 distinct binary words of length 29, each of weight 12, with minimum Hamming distance 12 (so also A(29,12,17) at least 129 by complement), which exceeds the lower bound 124 and does not exceed the upper bound 298 of the A(29,12,12) cell as recorded in RECORD.md from the table fetched at 2026-12-06T20:52:14Z.
conditions: all three reviewers re-fetched the table and found the page byte-identical to the claimant's fetch at 2026-12-06T20:52:14Z (sha256 3498f4eb..., Last-Modified Sun, 06 Dec 2026 17:29:09 GMT); each ran in a fresh context that saw only the claim package and public pages. The REPRODUCE reviewer rebuilt the object byte for byte with how-we-built-it/rebuild.sh under g++ 14.2.0 on Linux x86-64, and again by hand, with every step and restart count equal to logs/job.log. The NOVELTY reviewer found at most 114 in the literature and at most 119 from shortening, lengthening and complementing the hosted neighbouring codes. The code is to be sent to A. E. Brouwer after this claim is reviewed and is not yet in his table.
2026-12-06: After the panel, the wording points in reproduce.md (a, b) and criterion.md (1 to 3) were fixed in README.md, how-we-built-it/COMMANDS.md, the-record-we-beat/RECORD.md and HOW_WE_FOUND_IT.md, as the dated lines in those files say; the object, rebuild.sh, chain.tsv and the logs are unchanged.
