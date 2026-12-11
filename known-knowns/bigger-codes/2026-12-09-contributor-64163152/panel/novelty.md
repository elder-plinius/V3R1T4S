context: fresh delegated skeptic session

# NOVELTY: A(26,6,11)

The [primary table](https://aeb.win.tue.nl/codes/Andw.html) was fetched once through the web tool on 2026-12-09 before 09:03:52 UTC (the tool did not expose an exact fetch time). Its A(26,6,11) lower bound is 12504; the candidate's 12724 is 220 higher. The mirror A(26,6,15) has the same value by complement. No retry or access workaround was used.

The nearest V3 record is [open PR #1384](https://github.com/elder-plinius/V3R1T4S/pull/1384), 12723; [open PR #1364](https://github.com/elder-plinius/V3R1T4S/pull/1364) has 12544, while the [V3 trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md) lists an older 12222. I searched V3 open and closed PRs through the public GitHub API. The [candidate's source PR #55](https://github.com/DenysPiven/constant-weight-codes/pull/55) reports starting from 12723, then using twelve adaptive searches, 1705 snapshots, and CP-SAT repair to reach 12724. The source repository's main tree has no stronger listed code for this cell; it has no release assets.

I independently compared `claim/source/work/a26-6-11/start.txt` with `claim/code.txt`: 12536 shared words, 187 removed, 188 added. Connecting a removed and an added word when they conflict under distance 6 yields 83 components. Eighty-two have zero net gain; the sole improving component replaces 90 words with 91. Thus this exact candidate cannot be obtained from the named published object by independent insertions or a small final exchange. The source log documents the snapshot union and exact repair used to identify the improving set. This supports a coordinated replacement rather than a trivial local numerical polish; graph connectedness does not exclude every possible path through other intermediate codes.

I searched the last 24 months of code and literature, including [Echols](https://arxiv.org/abs/2608.13906), [Lysenstøen](https://arxiv.org/abs/2607.19550), and the [V3 known codes](https://github.com/elder-plinius/V3R1T4S/blob/main/known-knowns/bigger-codes/README.md). No equal or larger prior value for this cell surfaced. The case includes small seeded local-search gains as precedent, but the present verdict rests on the measured coordinated replacement and the strict numerical lead over the live table and public PRs.

pass: true
