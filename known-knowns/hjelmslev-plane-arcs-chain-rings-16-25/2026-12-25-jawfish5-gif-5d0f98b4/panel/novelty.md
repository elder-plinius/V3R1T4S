---
role: novelty
date: 2026-12-25
context: subagent
pass: true
---

# Panel: NOVELTY, hjelmslev-plane-arcs-chain-rings-16-25, m_14(T4) >= 222

context: subagent

Claim audited: object/T4_n14_k222_coords.txt lists 222 distinct points of the projective Hjelmslev plane PHG(2,T4), T4 = F4[X; a->a^2]/(X^2), the skew ring, with at most 14 on any line, so m_14(T4) >= 222. This skeptic was started only for the NOVELTY role, did not build the package, and did not read the other panel files.

## 1. Primary sources, fetched live (one plain GET each, User-Agent naming V3R1T4S)

| fetched (UTC, Date header) | URL | HTTP | notes | sha256 |
|---|---|---|---|---|
| 2026-12-25T16:06:54Z | https://arxiv.org/abs/2409.02099 | 200 | submission history shows only [v1], Tue, 3 Sep 2024 17:55:22 UTC; re-fetched 16:18:28Z, byte-identical | bd7d1b994737f09d927809dd81d42ad14925f8d14d0a73e9d16f80b1361c65f9 |
| 2026-12-25T16:06:54Z | https://arxiv.org/src/2409.02099 | 200 | gzip of Small_Arcs_2024_arXiv.tex (filename arXiv-2409.02099v1.gz) | 9f9f3abecf029e72b56d5f2e4dd6b2e1fb4506ba09b5852e6cec02643fa63b80 (gz); tex ec66d669e0ad34d449e2f9946f80bfc3f0bd9c61e4a528188ea69cbbc0d6d4f4 |
| 2026-12-25T16:06:56Z | https://www.algorithm.uni-bayreuth.de/en/research/Coding_Theory/PHG_arc_table/index.html | 200 | Kiermaier online table "Arcs in the projective Hjelmslev Planes", Last-Modified Wed, 16 Jun 2021 12:33:41 GMT; re-fetched 16:18:28Z, byte-identical | f36c2bae604fce79c7c8cc90f1788ee031a7404bf68a4379e57fe4714631ad1f |

- arXiv:2409.02099v1, Table 5 (label tbl:q=4), row n = 14, column T_4: 219-228: lower bound 219, upper bound 228. Ring notation checked in the source: S_4 = F4[X]/(X^2), T_4 = F4[X; a->a^2]/(X^2), S_5 = F5[X]/(X^2).
- Kiermaier online table, PHG(2,F4[X;x->x^2]/(X^2)), u = 14: 219.
- Best previously posted lower bound for this cell: 219. Claimed 222 > 219, and 222 <= 228.

## 2. Later literature and code (2024-09 to 2026-12-25)

- arXiv API, all:"Hjelmslev", newest first (16:06:57Z, HTTP 200, 16 entries). Submitted after 2409.02099: arXiv:2611.14277 (Pavlik, "Thales's theorem in higher dimensions"; the abstract, read at 16:09:19Z, mentions only a "Hjelmslev cuboid" in approximation theory) and arXiv:2602.12219 (Landjev, Rogachev, Rousseva, "A Chain Ring Analogue of the Erdos-Ko-Rado Theorem"; abstract read 16:09:18Z: intersecting families of subspaces, no arc sizes). Neither reports arc sizes in PHG(2,R).
- arXiv API, all:"projective Hjelmslev" (HTTP 200, 11 entries): newest is 2602.12219, then 2409.02099. arXiv API, all:"chain ring" AND all:arc (HTTP 200): only 2409.02099 and 1503.02941.
- arXiv API author searches, entries since 2024-09 (HTTP 200 each): Kiermaier (2612.00648, 2608.14437, 2510.02804, 2509.23483, 2504.04293: designs, Steiner systems, Boolean functions; none on Hjelmslev arcs), Honold (only 2409.02099), Landjev (2602.12219, 2601.00250, 2503.08948, 2502.13271), Rousseva (2602.12219, 2601.00250, 2502.13271). arXiv:2601.00250 (Kurz, Landjev, Rousseva, "Optimal codes and arcs for the generalized Hamming weights") is about codes and arcs in PG for generalized Hamming weights, not Hjelmslev planes.
- Kiermaier's publication list, https://www.mathe2.uni-bayreuth.de/michaelk/ (16:07:35Z, HTTP 200, Last-Modified Tue, 15 Dec 2026 10:09:38 GMT): lists "New results on arcs in projective Hjelmslev planes over small chain rings (with Thomas Honold and Ivan Landjev) preprint. arXiv: 2409.02099". No journal version and no later Hjelmslev-arc paper is listed; his later items are designs, Steiner systems and Boolean functions.
- OpenAlex: works citing W4402955460 (the arXiv DOI record of 2409.02099) returned 1 item, a 2011 paper (metadata noise); search "Hjelmslev arc" since 2024-09-01 returned 32 items, of which the only Hjelmslev-geometry item is 2409.02099 itself (plus arXiv:2612.17979 on symplectic graphs over finite rings, unrelated to arc sizes). Crossref bibliographic searches since 2024-09-01 found no later paper on arcs in projective Hjelmslev planes over chain rings of order 16 or 25. Semantic Scholar returned 429 and was not retried. Web searches for later improvements returned only 2409.02099, older papers and the Bayreuth table.
- Kiermaier's data files linked from the online table (fetched 16:07-16:09Z, HTTP 200) give the published example arcs per cell; they were used for the object comparison in section 4.

## 3. V3R1T4S (live GitHub, elder-plinius/V3R1T4S)

- known-knowns/ (contents API, 16:08:19Z and again 16:18:26Z, HTTP 200): 98 folders, none for hjelmslev-plane-arcs-chain-rings-16-25; contents/known-knowns/hjelmslev-plane-arcs-chain-rings-16-25 returned 404. The target is still listed under known-unknowns/record-tables/hjelmslev-plane-arcs-chain-rings-16-25.md (raw, 16:09:01Z, HTTP 200), which says the win must strictly beat the live lower bound in arXiv:2409.02099 Tables 5-6 or any later published value.
- TROPHY_CASE.md (raw, HTTP 200, 16:18Z): no mention of Hjelmslev.
- Pull requests: all open and closed PRs listed through the pulls API (HTTP 200 on every page): 1,530 at 16:08:38-16:08:53Z and 1,533 at 16:18:11-16:18:25Z (newest created 2026-12-25T16:15:45Z). Searching titles, bodies and branch names for "hjelmslev" and "chain ring" found no PR about this target. Loose matches on "S4", "T4", "S5", "m14", "m23" were inspected and belong to unrelated targets.
- GitHub issue search for "hjelmslev" and for "chain rings" in the repo: 0 hits each. The repo has no releases.

## 4. Comparison with published objects

Kiermaier's data file for this plane, http://www.mathe2.uni-bayreuth.de/michaelk/data/HjelmslevArcs/p2-r2-m2-ringnr2-k2, lists one example arc for each u. Each published arc was mapped into the package's canonical right-module coordinates and compared with the claimed set (same coordinates, no symmetry applied):

- Published (219,14)-arc for this cell: the claimed set shares 143 points with it; the claimed set is not a subset of it, and it is not a subset of the claimed set. So the claimed arc is not the published arc plus points, nor the published arc minus points.
- Published neighbour (236,15)-arc: overlap 152 points; the claimed set is not a subset of it, so it is not obtained by deleting points from that published arc.
- For every other published arc in the file, the claimed set is not a subset of the published arc.
- Deletion test on the neighbour (236,15)-arc: turning it into a 14-arc means deleting a hitting set of the lines that carry more than 14 of its points. A CP-SAT solve capped at 10 seconds found a deletion of 20 points, leaving a 14-arc of size 216, which is below both the published lower bound 219 and the claimed 222. The solve did not prove optimality (it did not rule out a deletion leaving up to 222 or more), so this is evidence, not a proof, that deletion of the published neighbour does not reach 222.
- how-we-built-it/BUILD.md says the tabu search starts from a random greedy set, not from a published arc.

No published object for this cell or a neighbouring cell gives 222 by deletion, restriction, relabelling or another trivial edit that this check could find.

## 5. Verdict

The best posted lower bound for this cell is 219 (arXiv:2409.02099v1; the Kiermaier online table agrees). No later paper, table, data file, repository or V3R1T4S claim or PR gives a value of 222 or more. 222 strictly beats everything known for this cell. Novelty passes.

novelty: NEW (222 > 219, the best previously posted lower bound)

pass: true
