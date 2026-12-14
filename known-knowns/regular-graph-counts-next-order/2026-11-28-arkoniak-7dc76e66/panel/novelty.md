# Novelty verdict: C_4(52)
context: subagent (fresh, Agent tool)

## Primary fetches (one plain curl each, default UA, no retries)
- https://arxiv.org/abs/2609.31407 | 2026-11-28T02:08:17Z | HTTP 200 | Cheng and Xu, "Exact counting of unlabeled quartic graphs by permutation-cycle aggregation"; abstract: unrestricted and connected counts "through order 50". Largest order: 50.
- https://oeis.org/A006820 | 2026-11-28T02:08:17Z | HTTP 200 | entry data ends at n=28.
- https://oeis.org/A006820/b006820.txt | 2026-11-28T02:08:18Z | HTTP 200 | last line "28 567437240683788292989". Largest order: 28.
- https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+quartic | 2026-11-28T02:08:18Z | HTTP 200 | listed PR titles: regular-graph-counts-next-order for A002851(21), A006821(15), A006822(25), C_4(51), and "p1, quartic counts N=29..50 (Cheng-Xu Tables 4-5)". No title mentions order 52.
- https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+A006820 | 2026-11-28T02:08:19Z | HTTP 200 | same set (C_4(51) among them); nothing for 52. PR bodies were not opened (one fetch per page rule), so a 52 value inside the C_4(51) PR body is not excluded, only unlikely from the title.
- No block or challenge encountered.

## Repo (local copy)
- TROPHY_CASE.md: no quartic/regular-graph entry; known-knowns/ has no regular-graph-count directory. grep for the claimed values or "C_4(51/52)" finds nothing.

## Web searches (4 used)
1. "number of connected 4-regular graphs on 52 vertices": only OEIS A006820, a 2019 arXiv (1907.12455, order 23), matchstick papers. No 52 value.
2. "counting unlabeled quartic graphs 51 vertices OR 52 vertices ... 2025 2026": only Cheng-Xu (orders 29..50). No 51/52.
3. "Meringer regular graphs table ...": OEIS and Meringer's page (tables of connected regular graphs only to about 26 vertices for degree 4 range). No 52.
4. "github V3R1T4S quartic graphs order 51 A006820 pull request": nothing beyond OEIS and Cheng-Xu; no 51/52 value found publicly.

## Comparison
Published connected quartic counts end at 50 (Cheng-Xu) and 28 (OEIS). Order 52 is a new cell; no trivial edit of a published object yields a count (counts are exact integers, not constructions). The project's own C_4(51) PR is a different cell. Residual caveat: PR bodies unread. No equal or better public value for C_4(52) found.

pass: true
