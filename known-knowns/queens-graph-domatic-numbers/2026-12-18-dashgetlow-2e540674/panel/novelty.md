# Novelty review of the Q12 total domatic lower bound, p1
context: fresh subagent

I find a genuine improvement from 18 to 19 for total domatic partitions of the 12 by 12 queens graph. This review covers the lower bound alone. The candidate shares several class shapes with earlier work. The improvement is the full packing.

## Status and search

One direct GET of [Lauri's corrigendum](https://www.dmlett.com/archive/v18/DML26_v18_pp34-35.pdf) returned HTTP 200 at 2026-12-18 19:02:11 UTC (server Date, completed 19:02:13 UTC). SHA-256 b4eb41f90a01eb7af70ff6b8428bf9fa67d0f7b7aff37b48b7865acc2956d154 matches the supplied PDF. Table 1, p. 34, tdom row, quotes “18–20” at n = 12. The ordinary domatic entry is 20–21. [Lauri 2025](https://www.dmlett.com/archive/v16/DML25_v16_pp94-99.pdf), Fig. 3.3(c) and Thm. 3.7, gives the 18-class witness. I compared the printed 3.3(c) data with the supplied transcription. [Hedetniemi et al.](https://combinatorialpress.com/cn-articles/volume-235/on-the-domatic-numbers-of-queens-graphs/) give values for smaller boards and a general n+2 construction (Theorem 5.1), yielding only 14 here.

I searched the 2024-12-18 through 2026-12-18 interval, including a separate post-corrigendum search. Queries included “domatic numbers of queens graphs” with Lauri and corrigendum, “total domatic” queens 12 19, “tdom(Q_12)”, “total domatic 19-partition”, and coupon coloring. I checked web and arXiv literature results, including targeted queries for Hexagon, Zenodo, OSF, GitLab and GitHub. No later correction, paper, dataset or release found supplied 19 or 20 total classes on Q12. [Coloring Queens](https://arxiv.org/abs/2609.27674) concerns proper coloring.

I used the supplied snapshots from 19:00 UTC without re-requesting them. [A292192](https://oeis.org/A292192) gives ordinary domatic numbers through 10, ending 13,16. [A075458](https://oeis.org/A075458) and [A075324](https://oeis.org/A075324) concern minimum sizes of single dominating and independent dominating sets. None records the needed total partition. The supplied [GitHub release list](https://api.github.com/repos/elder-plinius/V3R1T4S/releases?per_page=100) at 19:01:26 UTC was empty.

GitHub repository search for queens domatic, global code searches for the target slug, “tdom(Q_12)” with queens and the board's entire first row found no competing witness. I checked the live [trophy case](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md) (blob 18b731d7d4bf99efd323d48740284daccb8501b0, no matching entry) and searched the default branch for domatic. Unlike the pinned inventory, [known-knowns](https://github.com/elder-plinius/V3R1T4S/tree/f74d96a764569e8c1b6c59984784c593bca07cc4/known-knowns/queens-graph-domatic-numbers) contains Q10. The all-states PR search for domatic OR tdom OR “Q_12” confirmed the five relevant supplied hits. Closed [1063](https://github.com/elder-plinius/V3R1T4S/pull/1063) gives Q10 total 16. Open [1358](https://github.com/elder-plinius/V3R1T4S/pull/1358) gives Q11 total 17. Open [954](https://github.com/elder-plinius/V3R1T4S/pull/954) and [1069](https://github.com/elder-plinius/V3R1T4S/pull/1069) concern Q11 ordinary domination. Open [1062](https://github.com/elder-plinius/V3R1T4S/pull/1062) gives Q12 ordinary 21. Only one of those 21 classes totally dominates. A coarsening has at most one singleton group of source classes and all other groups must use at least two old classes each, giving at most 11 total classes.

## Direct tests

Run `python3 novelty.py` from this directory. It reads the supplied board, comparison.json and Lauri.txt. SHA-256 2e54067420fefa69de81c35d58cda330f6385200d3b3f3907374c7710cd549fe has eight 7-sets and eleven 8-sets. For every class and square, a different square in that class attacks the target. Four of the eight square symmetries preserve the unlabeled partition.

For each alignment let every old label choose its most frequent new label independently, counting disagreements. This permits arbitrary mergers. Reversing the roles permits pure splits. Both relax bijective relabeling. The minima over D4 for Q12 are as follows.

| Source | Changes allowing mergers | Changes allowing splits |
|---|---:|---:|
| Lauri 3.3(c), total 18 | 65 | 65 |
| Lauri 3.2(c), ordinary 20 | 86 | 88 |
| Lauri 3.4(c), independent 18 | 107 | 104 |
| PR 1062, ordinary 21 | 84 | 86 |

I also tried every contiguous embedding of Q10 and Q11 and arbitrary insertion of a row and column in Q11. For Lauri 3.3(a,b), PRs 1063 and 1358 the merger relaxation requires at least 62, 77, 71 and 73 changes respectively on the old cells. The other comparisons include Lauri 3.2(b), corrigendum 2(a–c), and PR 954.

Across independently chosen symmetries, candidate labels 0–3 match images of Lauri 3.3(c) labels 4 and 12, and 4–7 match images of 1, 6 and 11. At most four coincide in one orientation. Labels 4–7 also match shapes in 3.2(c), PR 1062 and embedded PR 1358. Labels 8–11 each move one square from an image of 3.3(c) label 15. These overlaps warrant credit to Lauri. Only eight candidate classes can be recovered intact even pooling all comparison boards with independent rotations, reflections and translations. For each of labels 12–18 the minimum symmetric difference is at least 10 against Q12 D4 classes and at least 7 even allowing arbitrary translations of any tested Q10–12 class. Simple reuse or a one-square adjustment per class therefore fails.

Search is limited to indexed and accessible results. I relied on supplied PR transcriptions, did not independently inspect every fork, and cannot exclude unpublished work, unindexed material or more complex combinations that redesign classes. No priority or independent discovery claim follows. I found no result subsuming this bound.

pass: true
