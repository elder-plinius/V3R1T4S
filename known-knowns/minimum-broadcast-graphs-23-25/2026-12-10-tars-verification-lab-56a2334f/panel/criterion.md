# CRITERION review — minimum-broadcast-graphs-23-25 (n = 25 branch)

## Findings
1. Object verified independently (my own stdlib script, not the claim's checkers): object/bcast_n25_e39.json has n = 25, 39 listed edges, 39 distinct, no loops, all endpoints in 0..24, so it is a simple graph. Degree sequence 3^22 4^3 (sum 78), as claimed. sha256 matches CLAIM.md (56a2334f…a52c).
2. Schedule model: every key 0..24 is present (all 25 sources, each with its own schedule). Each schedule has at most 5 rounds. Every call uses a graph edge, goes from a vertex informed at the start of the round to a vertex not yet informed, and no vertex is in more than one call per round (telephone model). All 25 sources inform all 25 vertices. The claim's tools/check_bcast.py and tools/check2.py also PASS; check_bcast.py correctly FAILs calibration/test_neg_C16.json, a null-model sanity check.
3. Literal criterion: the branch "25 vertices and at most 39 edges" is met exactly (39 ≤ 39). Criterion text: "a 39-edge 25-vertex graph improves the record".
4. Strict improvement over the published bar: the best published upper bound is B(25) ≤ 40 (Bermond et al.). This is confirmed by published/thesis_excerpt_p20-21.txt (Fakharan PhD, Concordia, Nov 2025: "B(25) = 38, 39, or 40 … unknown"), by published/A007192.html ("Upper bounds … a(25) are … 40"), and by my web search on 2026-12-10, which found no published 39-edge or smaller 25-vertex broadcast graph. 39 < 40 is a strict improvement. I found no published composition, such as vertex addition to the 24-vertex 36-edge graph, that reaches ≤ 39. If one existed, it would contradict the 2025 thesis statement. Residual: I did not exhaustively test compositions myself.
5. Composition statement: CLAIM.md says "Composition? No" (found by annealing plus a SAT oracle, no published object used as input). That satisfies the "state whether a composition" requirement. Nothing contradicts it.
6. Overstatement check: CLAIM.md says plainly "it does NOT settle B(25)" and gives B(25) ∈ {38,39} (lower bound 38 from DAM 2014). The phrase "settles B(25) in {38,39}" is loose wording but is immediately qualified and is accurate as a bound narrowing. README.md makes no settlement claim. No overstatement found. Minor: CLAIM.md/README.md point to "attempts/sat-sym", which is not in the claim folder. This is a side remark only and does not affect the object.
7. Partial wins: none are listed, and none are needed. This is a full-criterion win under the 25-vertex/≤39-edge branch, not a subsumed or stretched one.

confirmed_scope: object/bcast_n25_e39.json is a simple graph on 25 vertices with 39 edges and explicit telephone-model broadcast schedules of at most 5 rounds from each of the 25 sources, giving B(25) ≤ 39, strictly below the published bound 40, without settling B(25) ∈ {38, 39}.

Paths (relative to claim/): object/bcast_n25_e39.json, CLAIM.md, README.md, REPRODUCE.md, tools/check_bcast.py, tools/check2.py, calibration/test_neg_C16.json, published/thesis_excerpt_p20-21.txt, published/A007192.html, published/Fakharan_PhD_F2025.pdf

context: knowledgeWork subagent
pass: true
