# Ordinary domination of the 13 × 13 queens graph

status: CONFIRMED_PARTIAL
partial_win: p3
confirmed_scope: The ordinary domatic number of the 13 by 13 queens graph is exactly 22.
reviewed_utc: 2026-12-28T14:35:59.315962+00:00

I reviewed the three independent decisions, original evidence, complete census checks, solver logs and public-source receipts. [Reproduction](reproduce.md), [criterion](criterion.md) and [novelty](novelty.md) passed for one exact value. All 3,718 demands passed. All 288 possible sevens hit the 13 marks. At least 15 disjoint sevens would be necessary for 23 classes. Both independently regenerated encodings admit 22 and exclude 23 with checked certificates. The exhaustive geometry check justifies their shared counting premise.

[Lauri’s Table 1](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf) returned HTTP 200 at 2026-12-28T14:31:36.398156+00:00 and ends at order 12. The three named OEIS entries supplied no matching value. The strongest prior ordinary lower bound found was 21, implied by the independent partition in PR 1618. The public search found no equivalent earlier result or routine propagation to this attainment. Credit the attainment of 22 and resulting equality together. Neither the individual seven-sets nor the weighted upper bound receives separate novelty credit.

This is a local p3 decision subject to the pinned kit check. The six smaller-board intervals are outside this scope. Public coverage cannot guarantee historical priority or external acceptance.
