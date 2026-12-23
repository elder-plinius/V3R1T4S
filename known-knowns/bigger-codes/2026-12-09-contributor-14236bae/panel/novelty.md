context: fresh delegated skeptic session

# NOVELTY: A(25,4,6)

The [primary table](https://aeb.win.tue.nl/codes/Andw.html) was fetched once through the web tool on 2026-12-09 before 09:03:52 UTC (the tool did not expose an exact fetch time). Its A(25,4,6) lower bound is 7800; the candidate's 7954 is 154 higher. The mirror A(25,4,19) has the same value by complement. No retry or access workaround was used.

The nearest V3 record is [open PR #1375](https://github.com/elder-plinius/V3R1T4S/pull/1375), 7951; [merged PR #1348](https://github.com/elder-plinius/V3R1T4S/pull/1348) has 7891. I searched V3 open and closed PRs through the public GitHub API. The [candidate's source PR #4](https://github.com/DenysPiven/constant-weight-codes/pull/4) reports starting from 7951, using a 150-second cached-neighborhood search, and reaching 7954. The source repository's main tree has no stronger listed code for this cell; it has no release assets.

I independently compared `claim/source/work/a25-4-6/start.txt` with `claim/code.txt`: 7569 shared words, 382 removed, 385 added. Connecting a removed and an added word when they conflict under distance 4 yields ten components. Nine have zero net gain; the sole improving component replaces 371 words with 374. Thus this exact candidate cannot be obtained from the named published object by independent insertions or a small final exchange. The source search log records intermediate 7952 and 7953 values after millions of iterations. This supports a coordinated replacement rather than a trivial local numerical polish; graph connectedness does not exclude every possible path through other intermediate codes.

I searched the last 24 months of code and literature, including [Echols](https://arxiv.org/abs/2608.13906), [Lysenstøen](https://arxiv.org/abs/2607.19550), the [V3 trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), and its [known codes](https://github.com/elder-plinius/V3R1T4S/blob/main/known-knowns/bigger-codes/README.md). No equal or larger prior value for this cell surfaced. The case includes small seeded local-search gains as precedent, but the present verdict rests on the measured coordinated replacement and the strict numerical lead over the live table and public PRs.

pass: true
