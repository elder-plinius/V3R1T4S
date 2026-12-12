# NOVELTY skeptic: second panel slot (independent review)

context: knowledgeWork subagent

Disclosure: this is the **second** NOVELTY review of this claim. An earlier NOVELTY skeptic failed it on procedure only, because its live fetch of the thesis PDF returned HTTP 403. That report (panel/novelty_attempt1_FAIL.md) was **not read** here, so this review is independent. The user explicitly authorized this second review with that failure disclosed.

Claim under review: claim/object/bcast_n25_e39.json. It is a 25-vertex, 39-edge graph with 5-round telephone-model broadcast schedules from every vertex, which would give B(25) <= 39. The published bounds are 38 <= B(25) <= 40. The claim says it was found by local search and is not a composition.

## 1. Primary status source (fetched once, no retries)
- Archived copy: panel-work/novelty2/Fakharan_PhD_F2025.pdf (identical to claim/published/Fakharan_PhD_F2025.pdf).
  - It was fetched from https://spectrum.library.concordia.ca/id/eprint/996508/1/Fakharan_PhD_F2025.pdf at 2026-12-10T11:27:55Z with HTTP 200 (provenance as stated by the parent).
  - I recomputed its sha256 myself: `50049e5c16c5de93455a3330d78621206acaca15ce4188282a6e01366b2033a0`. This **matches** the pinned value. The PDF has 162 pages and was created 2025-11-26.
- Live fetch: I tried the same URL **once** at 2026-12-10T13:08:13Z. The result was **HTTP 403 Forbidden** (Apache/2.4.71 page, 335 bytes, body sha256 0246b604…2f29, kept in panel-work/novelty2/skeptic-work/live_fetch_403_body.html). The live source is blocked, so **this review relies on the archived copy**. The instruction names that copy as the honest primary fetch.
- Value quoted from the archived thesis, §1.3, printed pp. 20-21 (PDF p. 31): "A broadcast graph on 24 vertices and 36 edges was constructed by Bermond et al. [15]. This gives B(24) ≤ 36 … it was demonstrated that B(25) ≥ 38. Additionally, a broadcast graph on 25 vertices and 40 edges, constructed by Bermond et al. [15], allows us to conclude that B(25) = 38, 39, or 40. From 2014 till now, the values of B(23), B(24) and B(25) are unknown."
  - [15] is Bermond, Hell, Liestman, Peters, "Sparse broadcast graphs", DAM 36(2):97-130, 1992.
  - The rest of the thesis gives no better bound for n=25. Its general bound B(n) ≤ ⌈n⌊log n⌋/2⌉ evaluates to 50 at n=25.
- **Primary status value: B(25) <= 40, and the cell is open (38/39/40).**

## 2. Secondary sources
- OEIS A007192, https://oeis.org/search?q=id:A007192&fmt=text, fetched 2026-12-10T13:08:33Z, HTTP 200. Data ends at a(22)=31 (revision #13, Jul 21 2015). Quote: "%E A007192 Upper bounds for the next three entries a(23), a(24), a(25) are 34, 36, 40." The claim's copy, claim/published/A007192.html (sha256 95b8af8d…7efa37), has the same sentence.
- DAM 2014, doi 10.1016/j.dam.2014.05.018. Crossref API fetched 2026-12-10T13:09:54Z, HTTP 200.
  - Paper: Barsky, Grigoryan, Harutyunyan, "Tight lower bounds on broadcast function for n=24 and 25", DAM 175 (Oct 2014) 109-114.
  - Abstract: "B(24) ≥ 35 and B(25) ≥ 38 … B(25)=38, 39 or 40". It cites the Bermond et al. 40-edge graph as the upper bound.
- arXiv 2611.34167v1 (Altay, Fakharan, Harutyunyan, submitted 2026-11-25). The abs page and PDF were fetched 2026-12-10T13:09:42Z / 13:09:47Z, HTTP 200. The PDF sha256 is 2e3c8224…9784. The export.arxiv.org API returned 503.
  - Content: a general upper bound B(n) ≤ ⌈n⌊log n⌋/2⌉ for n ≠ 2^k−1, from vertex deletion in KG(n+1). At n=25 this gives 50, so it is not competitive with 40 or 39. It makes no n=25-specific claim.
- Barsky MCompSc thesis (Concordia 2011). Its figures are the only source I found for the published 23/24/25/26-vertex graphs.
  - The live URL https://spectrum.library.concordia.ca/7474/1/Barsky_MCompSc_S2011.pdf returned 403 at 2026-12-10T13:11:06Z.
  - The Wayback copy https://web.archive.org/web/2024id_/https://spectrum.library.concordia.ca/7474/1/Barsky_MCompSc_S2011.pdf returned 200 at about 13:11:24Z. It has 76 pages, sha256 32dc7586…4803, and is saved in skeptic-work/.
  - Its Table 3 gives "25 | 38,39,40".
- Literature and code from the last 24 months:
  - Web searches (2026-12-10) found nothing better than 40 for n=25. The only recent related works are arXiv 2611.34167, arXiv 2607.07260 (relaxed broadcast graphs, a different problem), arXiv 2503.04511 (source-oblivious broadcast, asymptotic results), the Fakharan thesis, and Fakharan–Harutyunyan DAM 389 (2026) on dimensional schemes. None improves B(23..25).
  - GitHub repository search for "minimum broadcast graph" and similar terms returned 0 repos. GitHub code search for "minimum broadcast graph" returned 13 hits and for A007192 about 512 hits; I checked the relevant ones. The relevant hits are only V3R1T4S's own bank files, DeepMind formal-papers Lean files for 2503.04511 and 2607.07260, and Frostbyrne/oeis-extend.
  - Frostbyrne/oeis-extend's data/entries/A007192.seq is a mirror of the OEIS entry, still with upper bound 40. Its screen.json marks A007192 as "feasible": false. Its releases v0.1.0, v0.2.0 and v0.2.1 have no assets.

## 3. The V3R1T4S repo (read-only, GitHub API, 2026-12-10T13:10:01Z–13:10:14Z)
- TROPHY_CASE.md (blob 18b731d7…, 31306 bytes) has no "broadcast" entry and no B(23..25) entry.
- known-knowns/ has 95 entries. None concerns broadcast graphs.
- Pull requests: all 1354 PRs were listed (open and closed, paginated). Titles and bodies were searched for broadcast, B(25), minimum-broadcast and telephone.
  - The only hit is #679, "[bank] minimum-broadcast-graphs-23-25" (closed). It is the bank proposal and carries no result.
  - No open or closed PR claims a 39-edge (or better) n=25 graph.
- Releases: 0.
- Code search in the repo finds only known-unknowns/graphs-games-automata/minimum-broadcast-graphs-23-25.md (still "open"), plus unrelated files.

## 4. The object itself (independent checks)
- claim/object/bcast_n25_e39.json has sha256 56a2334f6dac5d1db5ea4fc1faf4152784e0d8cf5477f5bd9b2a28d9f061a52c, which matches CLAIM.md. It is byte-identical to claim/search/cert_ls_25_39_6.json.
- My own stdlib checker confirms: n=25, 39 distinct simple edges, degree sequence 3^22 4^3. For all 25 sources it confirms valid matchings, informed→uninformed calls, ≤5 rounds and all vertices informed.
- An independent pysat (CaDiCaL) encoding I wrote also finds all 25 sources broadcastable in 5 rounds.
- The claim's tools give the same result: tools/check_bcast.py prints "PASS edges=39 n=25 rounds=5" and tools/check2.py prints "PASS2 … sources=25".
- |Aut(object)| = 1, girth 5, diameter 4.
- No single edge can be removed with the graph still a broadcast graph (so no free 38).
- Provenance: search/ls.py starts from `randgraph()`, a random configuration-model graph on degree sequence 4:3,3:22, and applies double-edge swaps. No published graph is an input.

## 5. Comparison with published objects for this cell and the neighbouring cells
All reconstructions, scripts and outputs are in panel-work/novelty2/skeptic-work/. Isomorphism was tested with networkx and broadcast with the SAT encoding.

- **Bermond et al. 25-vertex, 40-edge graph (the key extra check).** The 1992 paper is paywalled. The graph is drawn as Barsky 2011, Fig. 22 (p. 40), a 5-fold rotationally symmetric drawing: five 5-cycles plus long chords.
  - Pixel tracing of the embedded image recovers only **35** edges: five C5s plus two chord orbits. That traced graph is not a broadcast graph (0/25 sources), and the figure cannot be the full 40-edge graph, because a degree-2 vertex with two degree-4 neighbours reaches at most 1+15+8 = 24 < 25 vertices.
  - I enumerated every 5-edge rotation orbit that could complete it. Exactly two completions are broadcast graphs, and they are mirror images (isomorphic).
  - The reconstructed graph G40 (skeptic-work/bermond25_40_reconstructed.json, sha256 9bec03fe…2024) has 40 edges, degree sequence 3^20 4^5, |Aut| = 5, and broadcasts from all 25 sources in 5 rounds. It is consistent with the published "25 vertices, 40 edges".
  - Results:
    - The object is **not** isomorphic to G40 minus any edge (all 40 tested).
    - The object plus any of its 261 non-edges is **not** isomorphic to G40.
    - The object is not even a (non-induced) subgraph of G40.
    - **No** single-edge deletion of G40 is still a broadcast graph, so plain deletion from the published object does not give 39.
  - Limitation: G40 is a reconstruction (35 traced edges plus 5 SAT-inferred edges, unique up to mirror symmetry among 5-fold-symmetric completions). It was not read from the 1992 paper.
  - A reconstruction-independent invariant argument covers any 40-edge published graph H40. The object equals H40 − e only if H40 = object + one non-edge. Every such graph has degree sequence 3^20 4^5, 3^21 4^3 5^1 or 3^22 4^1 5^2, so its min degree is ≥ 3. Barsky's own drawing, however, has min degree 2, so a degree-2 graph cannot match. This argument rests on degrees only; the isomorphism tests above are the strong check.
- **Neighbour n=26, B(26)=42 (Zhou–Zhang; Barsky Fig. 7).**
  - Reconstruction: skeptic-work/g26_42_reconstructed.json (e16d42e3…195b), C26 plus 16 chords, 42 edges, 3^20 4^6. It is verified broadcast from all 26 sources in 5 rounds.
  - Deleting any of its 26 vertices gives a graph that is **not** broadcast; 20 of these deletions leave 39 edges.
  - Deleting any degree-4 vertex and adding any one edge (1572 graphs with 39 edges) gives no broadcast graph and nothing isomorphic to the object.
- **Neighbour n=24, B(24) ≤ 36 (Bermond et al.; Barsky Fig. 10).**
  - Reconstruction: skeptic-work/g24_36_reconstructed.json (637eacd3…024), 36 edges, 3-regular, verified broadcast from all 24 sources.
  - Adding a vertex of degree 3 in all C(24,3) = 2024 ways gives no broadcast graph.
  - The object minus any degree-3 vertex is not isomorphic to G24. Because the object has min degree 3, this covers every "G24 + one vertex + 3 edges" route.
- **Neighbour n=23, B(23) ≤ 34 (Barsky Fig. 28).**
  - The pixel trace gives a 35-edge graph (C22 plus a hub plus 13 chords) that is verified broadcast; it does not give the stated 34. No edge of it can be removed while it stays broadcast, so this reconstruction is imperfect (limitation).
  - The object minus any 2 vertices is not isomorphic to it.
- **Relabelling and symmetry:** the object has a trivial automorphism group. It is not a symmetric or relabelled copy of any of the above.
- **Numerical polish:** not applicable, since the object is discrete.
- Composition: I agree with CLAIM.md that the object is not a composition, and no published component is visible in it.

## 6. Verdict
- Best published value at claim time: B(25) <= 40. Sources: the archived thesis pp. 20-21 (sha256 verified), OEIS A007192, DAM 2014, and Barsky 2011. Nothing newer (arXiv 2611.34167 gives 50) and no repo PR or trophy beats or equals 39.
- The object gives 39 < 40, a **strict** improvement, not a tie. It is valid from every source (independently checked).
- It is not a published object or a trivial edit of one (edge deletion, vertex deletion, vertex deletion plus an edge, vertex addition, relabelling and symmetry all checked against reconstructions of the 23-, 24-, 25- and 26-vertex published graphs), and it is not seeded from a published object.
- It does not settle B(25), which remains 38 or 39.
- Caveats:
  - The live thesis URL returned 403 on the single attempt. As instructed, the review relies on the sha256-pinned archived 200 copy.
  - The published 40-, 36-, 42- and 34-edge graphs are reconstructions from Barsky's figures, not from the 1992 paper.

pass: true
