# NOVELTY panel: minimum-broadcast-graphs-23-25 (n=25, 39 edges)

context: knowledgeWork subagent

## Verdict
FAIL on procedure. I fetched the primary status source once and got HTTP 403. The brief says a block means fail. On substance, everything else I could check found no published or trivially derived 25-vertex broadcast graph with 39 or fewer edges.

## 1. Primary status source (one fetch, no retry)
- URL: https://spectrum.library.concordia.ca/id/eprint/996508/1/Fakharan_PhD_F2025.pdf
- Time: 2026-12-10T12:21:44Z (UTC)
- Result: **HTTP 403 Forbidden**. The 335-byte body was the Apache page "You don't have permission to access this resource." I got no value from it, so the status could not be confirmed live.
- I did not use the claimant's stored copy to stand in for the live fetch. Their copy is published/Fakharan_PhD_F2025.pdf, and published/thesis_excerpt_p20-21.txt says: "a broadcast graph on 25 vertices and 40 edges, constructed by Bermond et al. [15], allows us to conclude that B(25) = 38, 39, or 40. From 2014 till now, the values of B(23), B(24) and B(25) are unknown." A web-search snippet of the same PDF (indexed text, not a fetch) shows the same wording.

## 2. Other sources (fetched; times are UTC)
- OEIS A007192, https://oeis.org/A007192/internal, 2026-12-10T12:21:53Z, HTTP 200. It says: "Upper bounds for the next three entries a(23), a(24), a(25) are 34, 36, 40." It also gives a(26)=42 (Saclé; Chen; Zhou & Zhang).
- DAM 2014, doi 10.1016/j.dam.2014.05.018 (abstract via search, 2026-12-10 ~12:26Z): "B(24) ≥ 35 and B(25) ≥ 38 ... B(25) = 38, 39 or 40". It also says "A broadcast graph on 25 vertices and 40 edges was constructed by Bermond et al." Barsky's MSc thesis (Concordia 2011, Table 6) gives the same: lower bound 38, upper bound 40.
- arXiv 2611.34167, https://arxiv.org/abs/2611.34167, 2026-12-10T12:21:53Z, HTTP 200. Altay, Fakharan and Harutyunyan, 25 Nov 2026. Theorem 4.2/4.10 gives B(n) ≤ ⌈n⌊log n⌋/2⌉ for odd n by deleting a vertex from KG(n+1). For n=25 that is ⌈25·4/2⌉ = **50**, so it does not beat 40.
- arXiv 2503.04511 (Fraigniaud & Harutyunyan, Source-Oblivious Broadcast, 2025) is asymptotic, O(n·L(n)). It has no small-n value.
- Harutyunyan/Liestman tables: "More broadcast graphs" (DAM 1999, doi 10.1016/s0166-218x(99)00108-0) covers general constructions such as compounding, vertex deletion and merging. The small-n table (Toronto mbgsmall page, after Bermond–Fraigniaud–Peters) has no B(25) below 40. B(26)=42 is from Zhou & Zhang (Appl. Math. Lett. 14 (2001) 1023–1026), whose Prop. 2.1 gives minimum degree 3 for n=26.
- A web search of the last 24 months (2026-12-10 ~12:26Z) found no 2025–2026 result giving B(23), B(24) or B(25) below 34/36/40.
- GitHub code search (authenticated, 2026-12-10T12:25:00Z) for "minimum broadcast graph" 25 returned 11 hits. They are the V3R1T4S bank file, an OEIS mirror, DeepMind Lean formalisations of 2503.04511, and RSS feeds. None contains a 25-vertex graph. A repository search found 0 repos.

## 3. Repo https://github.com/elder-plinius/V3R1T4S (read-only, 2026-12-10T12:21:55Z to 12:25Z UTC)
- TROPHY_CASE.md (raw, HTTP 200, 31306 bytes): no "broadcast" entry.
- known-knowns/: 98 target directories, none for minimum-broadcast-graphs. The only matching path is known-unknowns/graphs-games-automata/minimum-broadcast-graphs-23-25.md, which says the target is still open with B(25) in {38,39,40}.
- Pull requests: I scanned all 554 open and 800 closed (1354 total). The only match is #679 "[bank] minimum-broadcast-graphs-23-25 ...", created 2026-10-24T18:34:37Z, closed without merging. It adds the bank entry and has no result. No PR claims B(25) ≤ 39.
- Releases: 0, so there are no release assets.

## 4. Object checks (claim/object/bcast_n25_e39.json)
- sha256 56a2334f6dac5d1db5ea4fc1faf4152784e0d8cf5477f5bd9b2a28d9f061a52c matches CLAIM.md.
- My own checker, written separately from claim/tools/: simple graph, n=25, 39 distinct edges, degrees 3^22 4^3. All 25 sources have their own valid 5-round schedule (one call per vertex per round, informed→uninformed, every call on an edge), and every vertex gets informed.
- Structure: the automorphism group is trivial (order 1), diameter 4, girth 5, and the three degree-4 vertices (0, 1, 2) are pairwise non-adjacent. It is not a symmetric or Knödel-type construction.
- **Is it B(26)-minus-a-vertex?** The degree count fits a 3^20 4^6 B(26) graph minus a degree-3 vertex, so I tested this exhaustively. I tried all C(25,3)=2300 ways to add a 26th vertex of degree 3, giving 42 edges, and checked 5-round broadcast from all 26 sources with an exact SAT oracle (pysat/minisat). Result: **0 extensions are broadcast graphs.** So the object is not any 42-edge 26-vertex broadcast graph minus a vertex, and that includes Zhou–Zhang, Saclé and Chen. A vertex of degree ≤2 is ruled out for n=26 (Zhou–Zhang Prop. 2.1).
- **Is it B(24) plus a vertex?** I deleted each of the 25 vertices in turn and checked all 24 sources by SAT. Every 24-vertex result (36 edges after deleting a degree-3 vertex, 35 after a degree-4 one) fails for 2 to 9 sources. So the object is not any 24-vertex broadcast graph plus a vertex, and that covers Bermond's 36-edge B(24) graph.
- Known constructions: KG(26) minus a vertex gives 50 edges (2611.34167). The Bermond et al. B(25) graph has 40 edges. No published deletion, restriction or vertex-deletion rule I found gives ≤39.
- Limitation: I could not get a machine-readable copy of the Bermond et al. 40-edge B(25) graph. It exists only as a figure, e.g. Barsky Fig. 22. So I could not test directly whether the object is that graph minus one edge, up to relabelling. If it were, Bermond's graph would have a redundant edge, which no source reports.
- CLAIM.md says it is not a composition and not seeded from a published object. search/ls.py starts from a random graph with the given degree sequence (randgraph), which fits that statement.

## 5. Conclusion
- Substance: 39 < 40, the best published upper bound I could find, and there is no tie. I found no prior or trivially derived ≤39 object in the literature, OEIS, code search or the repo, and none in its open or closed PRs.
- Procedure: the brief requires one honest fetch of the primary status page, with a block counting as fail. That fetch returned HTTP 403 at 2026-12-10T12:21:44Z UTC, so I cannot certify the status live, and the verdict is fail. A re-run with a fresh, unblocked fetch of the status page could turn this into a pass if the page still shows B(25) ≤ 40.

pass: false
