# Novelty skeptic verdict
context: subagent (fresh, Agent tool)

Claim (claim/CLAIM.md): C_4(52) = 5196603151293430456260161479548121569691903395186738555, branch "connected quartic count at order 51 or more".

## Primary pages (one plain curl each, default User-Agent, no retries)
- https://arxiv.org/abs/2609.31407 : fetched 2026-11-28 02:07:22 UTC, HTTP 200. Cheng and Xu, v1 submitted 25 Sep 2026; abstract: counts "through order 50".
- https://oeis.org/A006820 : 2026-11-28 02:07:22 UTC, HTTP 200. Data ends at n=28 (567437240683788292989); references Cheng-Xu arXiv paper (pp. 9-10, 16) and Meringer's tables.
- https://oeis.org/A006820/b006820.txt : 2026-11-28 02:07:22 UTC, HTTP 200. Last line "28 567437240683788292989" (30 lines total, so max order 28).
So the largest published order seen is 50 (arXiv) and 28 (OEIS). Order 52 is not published in these sources.

## Repo
- TROPHY_CASE.md: no quartic/regular-graph entry (grep). known-knowns/: no regular-graph-counts directory or mention. The target id only appears in bank/targets.json. Not checked: Meringer's own tables page (not in my allowed page list), and I cannot query this repo's open or closed pull requests, so a competing or earlier submission of order 51/52 cannot be ruled out.

## Searches (2 of max 4 used)
1. "number of unlabeled connected quartic 4-regular graphs on 51 52 vertices": found only OEIS entries and the Cheng-Xu preprint (to order 50); no 51/52 values.
2. "Cheng Xu quartic graphs permutation-cycle aggregation order 51 OR 52 OR 55 OR 60 count": only the same preprint; no later values.
No code or release assets with counts above order 50 found. Not searched: GitHub release assets directly.

## Assessment
No equal or better public value was found; the value is beyond Cheng-Xu's table by two orders and is not obtainable by trivial edits of a published object (it is a new number, not a modified object; it seeds from Cheng-Xu's method, which the claim credits). However, I could not confirm absence from the repo's pull requests, and the search effort was limited, so I cannot genuinely confirm no equal value was public. Default applies.

pass: false
