context: fresh delegated skeptic session

# NOVELTY: A(24,4,5)

The [primary table](https://aeb.win.tue.nl/codes/Andw.html) was fetched once through the web tool on 2026-12-09 before 09:03:52 UTC (the tool did not expose an exact fetch time). Its A(24,4,5) lower bound is 1926; the candidate's 1932 is six higher. The mirror A(24,4,19) has the same value by complement. No retry or access workaround was used.

The nearest V3 record is [open PR #1376](https://github.com/elder-plinius/V3R1T4S/pull/1376), 1930; [open PR #1357](https://github.com/elder-plinius/V3R1T4S/pull/1357) has 1928, and [closed PR #1280](https://github.com/elder-plinius/V3R1T4S/pull/1280) has 1926. I searched V3 open and closed PRs through the public GitHub API. The [candidate's source PR #17](https://github.com/DenysPiven/constant-weight-codes/pull/17) reports starting from 1930, using twelve shared-cache search workers, and reaching 1932. The source repository's main tree has no stronger listed code for this cell; it has no release assets.

I independently compared `claim/source/work/a24-4-5/start.txt` with `claim/code.txt`: 1782 shared words, 148 removed, 150 added. Connecting a removed and an added word when they conflict under distance 4 yields nine components. Eight have zero net gain; the sole improving component replaces 138 words with 140. Thus this exact candidate cannot be obtained from the named published object by independent insertions or a small final exchange. The source search log records that only one of twelve workers reached 1932 after 15.6 million iterations. This supports a coordinated replacement rather than a trivial local numerical polish; graph connectedness does not exclude every possible path through other intermediate codes.

I searched the last 24 months of code and literature, including [Echols](https://arxiv.org/abs/2608.13906), [Lysenstøen](https://arxiv.org/abs/2607.19550), the [V3 trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), and its [known codes](https://github.com/elder-plinius/V3R1T4S/blob/main/known-knowns/bigger-codes/README.md). No equal or larger prior value for this cell surfaced. The case includes small seeded local-search gains as precedent, but the present verdict rests on the measured coordinated replacement and the strict numerical lead over the live table and public PRs.

pass: true
