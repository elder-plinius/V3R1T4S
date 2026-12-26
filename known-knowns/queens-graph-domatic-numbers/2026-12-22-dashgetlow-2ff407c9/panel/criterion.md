# Criterion review of Q12

context: fresh subagent

confirmed_scope: The total domatic number of the 12 by 12 queens graph is at most 19.

## Decision

I find the named partial win **p2**, a DRAT-certified upper improvement with two independently written encodings agreeing. I evaluate only the upper endpoint. Table 1 in the supplied Corrigendum gives 18–20 and the minimum size of a totally dominating class as seven. That minimum alone allows 20 classes, for example sixteen sizes of seven and four of eight. The published argument counting six-element dominating sets addresses ordinary domination. The archived OEIS entries concern ordinary domatic number or minimum domination or independent domination, and the five archived claims concern other cells. None of this prior mathematics yields this upper bound. Current literature and OEIS freshness remain a separate gate. I did no live search and make no finding on the full freshness criterion.

The logical alternative to exclude is existence of **any** partition into 20 totally dominating classes. A larger partition could be reduced to 20 by merging classes, since every open neighbourhood meeting a class still meets its superset. No statistical null, sampling threshold, symmetry hypothesis on the partition, assumed class-size distribution, or completeness claim about a list of small teams is required.

## Equivalence audit

I reconstructed every clause from the two specifications with a separate line-incidence test for attacks and explicit board orbits. The four complete byte streams match, including the headers. Every attack has distinct endpoints and a shared row, column or diagonal, irrespective of other occupants. Each of the 144 squares requires a witness in **every** class, including its own. This also forces nonempty classes.

* **A** uses an exact label at each square and open-neighbourhood clauses. With total weight 156, a least-weight team has size at most b = floor(156/k). At equality it avoids the twelve marks. Relabel it zero and rotate the entire board to put one of its lowest-orbit members at the canonical anchor. Rotation preserves all marks. Select b−2 slots in the large case or b−3 plus an anchor copy otherwise. Until coverage is complete, choosing the least team attacker of the first uncovered square gives a new member each time. Exact prefix ORs and cumulative hit tests satisfy even the one-way clauses. At capacity at most two members remain necessary. If coverage ends early the residual pair needs no new member. Repeats allow padding in either case. The pair and slots therefore extend any partition, while the original label clauses alone recover one from every model.
* **B** uses ray witnesses implying distinct five-bit words for distinct labels. Witness sets are disjoint. Unused cells can be assigned arbitrarily because all current witnesses remain. Conversely take the actual labels as witnesses. The D4-invariant weight totals 312. At 20 a least-weight team weighs at most 15, so has at most six cells or seven with no heavy cell and at most one fringe cell. At 19 the cap is 16, allowing up to seven or eight with no extras. Permitting one fringe cell in the larger branch only weakens the necessary condition. A global symmetry places a least-orbit member at its representative. The applicable size bound drops by one on non-neighbours of each square, including itself, since some witness must attack that square. Exact truncated counts extend the witnesses, and the forward merges force every reached threshold by splitting it across the children.
* These are separate generators with different adjacency constructions, label representations, symmetries, averaging weights and auxiliary constraints. Neither imports the other or conditions the 20-case on a known board. Sharing the solver and the averaging idea does not require trusting one encoding to establish the other.

## Verification chain

I checked the archived source version, build list, driver, session checks, launch and input manifests, commands, original formula hashes, both full binary trace hashes and lengths, and all four result log hashes. The driver uses the CaDiCaL 2.1.3 library, reads the formula once and calls solve once. The callback suggests decisions, accepts every model, provides no clauses and inherits zero external propagation. No assumptions or imported proofs occur. The archived build records support provenance without constituting an independent binary rebuild.

| Case | Variables | Clauses | Dedicated record |
| --- | ---: | ---: | --- |
| A20 | 36,105 | 1,043,995 | UNSAT 20, drat-trim VERIFIED 0, 8,685,177,670 bytes |
| B20 | 35,357 | 142,549 | UNSAT 20, drat-trim VERIFIED 0, 593,529,437 bytes |
| A19 | 41,585 | 1,072,899 | SAT 10, every clause true |
| B19 | 37,334 | 157,820 | SAT 10, every clause true |

For each 20-case the same formula and proof hashes occur in both jobs. The checker reports the exact dimensions and byte count and backward verification from the empty clause. The binary flag and progress display do not bypass checking. The older static proofs have different hashes and are excluded. I used the recorded runs only. The A checker reports elapsed wall time across a longer interval than the monitored awake time. Both records are consistent with their respective clocks.

The 19-case runs are guided by known models. The returned complete assignments match those models, satisfy every original clause and decode to one label per cell with all 2,736 required attacks per board. I also checked both original boards. A blind rediscovery is not required by the stated SAT comparison. Tiny SAT and UNSAT outcomes agree with direct enumeration, and the checker rejected the false empty-clause trace on the SAT case.

The read-only checker is in `criterion-files/audit.py` and its output in `criterion-files/results.txt`. It checks correspondence to the recorded verification and never invokes a solver or a proof checker.

pass: true
