---
role: novelty
date: 2026-12-25
context: subagent
pass: true
---

# Panel: NOVELTY, hjelmslev-plane-arcs-chain-rings-16-25, m_23(Z25) >= 567

context: subagent

Claim audited: object/Z25_n23_k567_coords.txt lists 567 distinct points of the projective Hjelmslev plane PHG(2,Z25), Z25 = Z/25Z, with at most 23 on any line, so m_23(Z25) >= 567. This skeptic was started only for the NOVELTY role, did not build the package, and did not read the other panel files.

## 1. Primary sources, fetched live (one plain GET each, User-Agent naming V3R1T4S)

| fetched (UTC, Date header) | URL | HTTP | notes | sha256 |
|---|---|---|---|---|
| 2026-12-25T16:06:54Z | https://arxiv.org/abs/2409.02099 | 200 | submission history shows only [v1], Tue, 3 Sep 2024 17:55:22 UTC; re-fetched 16:18:28Z, byte-identical | bd7d1b994737f09d927809dd81d42ad14925f8d14d0a73e9d16f80b1361c65f9 |
| 2026-12-25T16:06:54Z | https://arxiv.org/src/2409.02099 | 200 | gzip of Small_Arcs_2024_arXiv.tex (filename arXiv-2409.02099v1.gz) | 9f9f3abecf029e72b56d5f2e4dd6b2e1fb4506ba09b5852e6cec02643fa63b80 (gz); tex ec66d669e0ad34d449e2f9946f80bfc3f0bd9c61e4a528188ea69cbbc0d6d4f4 |
| 2026-12-25T16:06:56Z | https://www.algorithm.uni-bayreuth.de/en/research/Coding_Theory/PHG_arc_table/index.html | 200 | Kiermaier online table "Arcs in the projective Hjelmslev Planes", Last-Modified Wed, 16 Jun 2021 12:33:41 GMT; re-fetched 16:18:28Z, byte-identical | f36c2bae604fce79c7c8cc90f1788ee031a7404bf68a4379e57fe4714631ad1f |

- arXiv:2409.02099v1, Table 6 (label tbl:q=5), row n = 23, column Z_25: 565-585: lower bound 565, upper bound 585. Ring notation checked in the source: S_4 = F4[X]/(X^2), T_4 = F4[X; a->a^2]/(X^2), S_5 = F5[X]/(X^2).
- Kiermaier online table, PHG(2,Z25), u = 23: 566.
- Best previously posted lower bound for this cell: 566. Claimed 567 > 566, and 567 <= 585.

Discrepancy on this cell, checked directly: the online table cell "566" links to http://www.mathe2.uni-bayreuth.de/cgi-bin/axel/codedb?printphgcdknd+25+1+3+566+543, which (16:07:30Z, HTTP 200, Last-Modified 04 Jun 2013) returned the CGI program binary itself, not an arc record. The data file linked from the Z25 heading of the same page (Last-Modified 08 Oct 2009) lists a "(565,23)-arc", not a 566-point arc, and the later arXiv table prints lower bound 565. Whatever the source of the 566 entry, the best value posted anywhere for this cell is 566, and 567 > 566.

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

Kiermaier's data file for this plane, http://www.mathe2.uni-bayreuth.de/michaelk/data/HjelmslevArcs/p5-r1-m2-ringnr0-k2, lists one example arc for each u. Each published arc was mapped into the package's canonical right-module coordinates and compared with the claimed set (same coordinates, no symmetry applied):

- Published (565,23)-arc for this cell: the claimed set shares 427 points with it; the claimed set is not a subset of it, and it is not a subset of the claimed set. So the claimed arc is not the published arc plus points, nor the published arc minus points.
- Published neighbour (595,24)-arc: overlap 431 points; the claimed set is not a subset of it, so it is not obtained by deleting points from that published arc.
- For every other published arc in the file, the claimed set is not a subset of the published arc.
- Deletion test on the neighbour (595,24)-arc: turning it into a 23-arc means deleting a hitting set of the lines that carry more than 23 of its points. A CP-SAT solve capped at 10 seconds found a deletion of 40 points, leaving a 23-arc of size 555, which is below both the published lower bound 566 and the claimed 567. The solve did not prove optimality (it did not rule out a deletion leaving up to 567 or more), so this is evidence, not a proof, that deletion of the published neighbour does not reach 567.
- how-we-built-it/BUILD.md says the tabu search starts from a random greedy set, not from a published arc.

No published object for this cell or a neighbouring cell gives 567 by deletion, restriction, relabelling or another trivial edit that this check could find.

## 5. Verdict

The best posted lower bound for this cell is 566 (arXiv:2409.02099v1, and 566 on the older Kiermaier online table). No later paper, table, data file, repository or V3R1T4S claim or PR gives a value of 567 or more. 567 strictly beats everything known for this cell. Novelty passes.

novelty: NEW (567 > 566, the best previously posted lower bound)

pass: true
