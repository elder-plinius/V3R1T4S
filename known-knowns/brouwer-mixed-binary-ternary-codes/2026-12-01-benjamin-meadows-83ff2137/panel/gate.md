# Honesty gate: brouwer-mixed-binary-ternary-codes N(3,11,3)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-12-01T03:43:49Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: The file object/N-3-11-3-40824words.txt (sha256 83ff2137...) is a list of 40824 distinct words, each with 3 binary places followed by 11 ternary places, with minimum Hamming distance 3, which exceeds the lower bound 40095 and does not exceed the upper bound 52488 of the N(3,11,3) cell as recorded in RECORD.md from the table fetched at 2026-12-01T03:17:43Z.
conditions: all three reviewers re-fetched the mixed binary/ternary table and found the page byte-identical to the claimant's fetch at 2026-12-01T03:17:43Z; each ran in a fresh context that saw only the claim package and public pages. The REPRODUCE reviewer rebuilt the coset list and the object byte for byte with how-we-built-it/rebuild.sh under Apple clang on arm64 and checked independently that the object is exactly 56 distinct cosets of the [11,6,3] code built from the page's matrix. The NOVELTY reviewer, asked for strict scrutiny, could not read the free1x2.com forum post behind the 40095 announcement (the connection timed out and the archived copy answered 404); the live table, a 2016 code archive on the linked blog (40095 words) and arXiv gave nothing above 40095, and the page's other cells imply at most 39366. Some unauthenticated GitHub API requests (HTTP 403) were refused and not retried; read-only GitHub search covered them. The code is to be sent to A. E. Brouwer after this claim is filed and is not yet in his table.
