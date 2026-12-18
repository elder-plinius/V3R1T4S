# Minimum broadcast graph, n = 25: a 39-edge broadcast graph (B(25) <= 39)

## What

object/bcast_n25_e39.json is a simple graph on 25 vertices with 39 edges and explicit telephone-model broadcast schedules of at most 5 rounds from each of the 25 sources, giving B(25) ≤ 39, strictly below the published bound 40, without settling B(25) ∈ {38, 39}.

The object object/bcast_n25_e39.json (sha256 56a2334f6dac5d1db5ea4fc1faf4152784e0d8cf5477f5bd9b2a28d9f061a52c) is a simple graph on 25 vertices with 39 edges (degrees 3 on 22 vertices, 4 on 3 vertices) plus, for every one of the 25 sources, its own explicit 5-round telephone-model schedule (a call [u,v] means u informs v; one call per vertex per round; caller informed at the start of the round, callee uninformed).

## Check it yourself

Python 3, standard library only, under a second:

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Two independently written checkers (verify-it-yourself/check_bcast.py, check2.py) both require a valid schedule from each of the 25 sources; a positive (hypercube Q4) and a negative (cycle C16) example check the checkers. Receipts: verify-it-yourself/RECEIPTS.md.

## Compared to

B(25), minimum number of edges of a 25-vertex graph that broadcasts from every vertex in ceil(log2 25) = 5 rounds. Published: 38 <= B(25) <= 40 (upper bound 40: Bermond, Hell, Liestman, Peters 1992; lower bound 38: Barsky, Grigoryan, Harutyunyan, Discrete Applied Mathematics 175 (2014) 109-114). Sources, fetch times and sha256 are in the-record-we-beat/record.md: Fakharan PhD thesis (Concordia 2025), OEIS A007192, the DAM 2014 abstract, arXiv 2611.34167. 39 is strictly below 40.

## Not claimed

Not claimed: that B(25) = 39 (the published lower bound is 38, so B(25) is still 38 or 39); anything for n = 23 or 24; any depth or degree optimality; any relation to a published graph (the graph is not a composition and no published object was an input). Caveats kept by the gate: the second NOVELTY review was needed because the first failed on procedure (HTTP 403 on the live thesis page, see panel/novelty_attempt1_FAIL.md); the live thesis page is still HTTP 403 and the review used a copy fetched with HTTP 200 earlier that day; the published graphs used for the structural comparison are reconstructions from Barsky's 2011 thesis figures because the 1992 paper is paywalled (details in panel/novelty.md and panel/gate.md).

## Credits

Tars-verification-lab (search, checking). Published work compared against: J.-C. Bermond, P. Hell, A. L. Liestman, J. G. Peters, "Sparse broadcast graphs", Discrete Applied Mathematics 36(2):97-130, 1992; L. Barsky, A. Grigoryan, H. A. Harutyunyan, "Tight lower bounds on broadcast function for n=24 and 25", Discrete Applied Mathematics 175 (2014), doi 10.1016/j.dam.2014.05.018; M. Fakharan, PhD thesis, Concordia University, 2025 (https://spectrum.library.concordia.ca/id/eprint/996508/); L. Barsky, MCompSc thesis, Concordia 2011 (figures); OEIS A007192; Altay, Fakharan, Harutyunyan, arXiv 2611.34167. Target from the V3R1T4S bank (minimum-broadcast-graphs-23-25).
