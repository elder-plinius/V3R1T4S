# The Record We Beat — best known upper bound for a(8)

- **Primary status table URL:** `https://oeis.org/A347025`
- **Fetch UTC:** `2026-12-11T03:17:44Z`
- **HTTP status:** `200`
- **Page HTML SHA-256:** `e6bd5364b8fc0f3781aeae46ccdcc26d2c497919b239bbdb9588c9e8ba780fe6`
- **JSON API SHA-256:** `41587fe3f72c5b4286aa78932be99107946efe9f363189c4f093fe0a84c8dcaa`
- **OEIS revision:** rev 111 (2026-09-27); lists `a(0..7) = 0,1,2,4,7,13,24,44` and lower bounds; no upper bound for `a(8)` appears in the entry.
- **Best known upper bound (ours, prior):** `a(8) <= 88` — PR #1497 (2026-12-14), independently panelled.
- **Best known bound before our work:** `a(8) <= 89` — derived by evaluating Loo's 2015 recursion (Theorem 8.1, `arXiv:1511.00170`) with `a(7) = 44` (William Blair, June 2026). Loo's published 2015 table itself lists 119 for `n = 8`.
- **Our new verified upper bound:** `a(8) <= 87` (SAT UNSAT at k=88, drat-trim `s VERIFIED`).
