context: fresh subagent (fork_turns none), REPRODUCE; scientific input limited to this claim bundle and independent inspection of its cited primary references
verdict: SURVIVES
claim_level: PROVED-HERE, using the published connected cubic census as KNOWN input

I wrote a standalone standard-library checker before opening either file in author-checkers/. Its definition quote was: "host vertices 0..15; every host pair must occur exactly once. Graph n10 has zero-based edges {(0,1),(0,2),(0,3),(0,5),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)}. Thus it is a K4 on roles 0..3, roof 4 adjacent to roles 1,2,3, and leaf 5 adjacent to role 0." The checker accepts the claim directory as its argument. It imports or executes no author code. I subsequently inspected the author checkers for comparison, without using their output. No author run notes, verdicts, logs, or another agent's work were consulted.

Definition and reduction audit

The literal edge set has degrees (4,4,4,4,3,1). It exactly matches Table 1's n10=G178 after subtracting one from Forbes and Griggs' labels, independently read in [the primary paper](https://arxiv.org/pdf/2004.08963), page 2. The four degree-four roles give a distinguished K4, even though the graph also contains another K4. The proof uses the distinguished degree-four core, so that ambiguity does not discard a copy.

A decomposition has 120/10=12 copies and hence 48 degree-four occurrences. A host vertex can support at most three; sixteen vertices provide exactly 48 slots. Thus every host occurs in exactly three distinguished cores. Distinct cores share at most one host, since two shared hosts repeat an edge. Each core therefore meets eight distinct others, and its disjointness graph is simple cubic on twelve labels. Each host supplies one triangle of intersecting labels; every intersecting pair belongs to exactly one such triangle. These sixteen triangles exactly partition the complement of the disjointness graph.

Conversely, a triangle partition of that complement gives twelve cores of size four: each label has complement degree eight and is in four triangles. Pair uniqueness ensures core intersections of size at most one. Every triangle becomes a different host in three cores. This reconstructs exactly the required core incidence systems. Relabeling a cubic representative or the sixteen resulting points only relabels a prospective design, and therefore loses no existence case.

Complete cubic and core coverage

I decoded every line of sources/cub12.g6 independently, checked its recorded SHA256, and matched all source indices and edge sets against object/cubic-models.json. All 94 listed models were checked simple and cubic; exactly 85 are connected. Exact adjacency-preserving bijection search, with invariant pruning only, checked every model pair for isomorphism and found no duplicate.

The connected count is an external published classification, rather than a new local enumeration of labeled order-twelve graphs. I independently read [Brinkmann, Goedgebeur and McKay, Generation of Cubic graphs](https://dmtcs.episciences.org/en/articles/551/download): its connected-graph scope, Theorem 3.5 and Table 1 give 85 at order twelve (page 72). I also read [McKay and Royle's construction paper](https://users.cecs.anu.edu.au/~bdm/papers/Gobstoppers.pdf), including its simple-graph convention and Proposition 1.5's completeness argument. The 85 verified nonisomorphic connected models therefore exhaust that classification. The House of Graphs landing page exposed only a JavaScript shell; I did not treat that shell as evidence for a numerical count, retry a blocked endpoint, or bypass access restrictions.

Every simple cubic component has even order at least four. Consequently the only disconnected order-twelve partitions are 4+8, 6+6 and 4+4+4. My separate labeled-graph generator exhaustively fills each smallest unfinished vertex with every possible remaining neighbor set, pruning only impossible residual degree. It generated 1, 70 and 19355 labeled cubic graphs at orders 4, 6 and 8, and found respectively 1, 2 and 5 connected isomorphism classes. All 5+3+1 unions match the nine disconnected models, exactly once. Thus disconnected cases are covered as well.

For each of all 94 models, I independently formed every triangle in K12-D and enumerated every exact cover of its edges, without a cap, quotient, sampling or heuristic exclusion. Branching on an uncovered edge with the smallest compatible domain cannot lose an exact cover; every such cover chooses exactly one incident triangle there. All 44488 enumeration states were exhausted. The resulting sets agree exactly with object/cases.jsonl: 3172 distinct cases. I checked every case's sixteen triangles, exact complement-edge coverage, twelve four-point cores and point/core incidence equality. Models with no triangle decomposition were checked by exhaustive empty-result enumeration as well.

Residual branches and CNF

For every core case, I independently generated all six-tuples (head, sorted triangle, roof, leaf). Every head is allowed; roof and leaf range over all distinct hosts outside the core. Roof-to-triangle edges and the head-to-leaf edge are required to avoid every core edge. The three triangle roles are interchangeable automorphisms, so sorting them loses no copy. No restriction on which hosts can serve as roofs or leaves was used. Each row has four residual edge columns and its own block selector. The full target is all 48 residual edges and twelve selectors. This is equivalent to choosing one injective n10 copy per core with every residual pair covered once.

The checker reconstructed and checked 429800 candidate rows across the cases. It traversed every node of object/tree.jsonl from its corresponding root with the actual accumulated row coverage. At every node it required a genuinely uncovered target column, and compared its children to the entire compatible row domain with neither omission nor repetition. It rejected successful covers represented as dead states, checked case identity, child existence, strict postorder, unique reachability, and all state identifiers. All 44438 states and 41266 branches were checked; there are 24349 dead leaves and maximum branch depth six. There were no uncovered nodes or missing domains.

I reconstructed all 44439 clauses of object/n10-tree.cnf, including the root disjunction and every state implication, and compared the complete ordered clause list and header. A hypothetical design chooses a matching root and, whenever that state's selected column is still uncovered, exactly one compatible design row. Completeness of each branch domain preserves the design down the finite tree. No successful state or compatible terminal branch exists. Equivalently, such a design would make its root-to-leaf path satisfy the reconstructed CNF; every other state can be false. This verifies the direction needed for CNF UNSAT to exclude the original decomposition.

Complete LRAT audit

My independent RUP checker read the entire object/n10-tree.lrat against that exact clause database. For every addition, it negated the proposed clause, processed every positive antecedent in order, required each to be unit or the final conflict, and required an actual final conflict. It checked identifiers, availability and variable bounds and would reject unsupported RAT hints. It accepted all 20090 additions and 64528 antecedents, with no deletions, ending at empty clause 64529. Thus the supplied LRAT proof proves UNSAT for the audited encoding. This was a complete certificate check, not a solver verdict or prefix check.

Evidence and reproducibility

The bounded independent run exited zero, completed in 21.506 seconds including runner overhead, and reported independent_audit_pass=true. It used one CPU and the 512 MiB limit; peak child RSS was 89868 KiB. All exhaustive loops completed well before a checkpoint interval; no timeout or partial search was used. Branch order is fixed by integer/lexicographic ordering, with no random choices or unordered-set branch selection. Definition fixtures included a valid injective map and an invalid repeated-image map.

Independent checker SHA256: 8ee7b74c457f5753aa2a7b15b1257e1ed59c32a67ffec837109050bf8d48ee1e.

Verified object SHA256 values:

- object/cubic-models.json: b81d7eb350f4d27bae8d6febba8da46b6a9563d93d4b264ee37738548cf1a752
- object/cases.jsonl: 635518a97a4b4c63166f6c5bc6753beb2ab68bab672a02ba8b60056724169257
- object/tree.jsonl: 8fd2106c99f5bd69f2f5f165b770127be85058f28586b3623bef40083a8e1d33
- object/n10-tree.cnf: 075a7c4615eb4412d64945e2a2f05d7850c75818533a983fde91159ae4d23187
- object/n10-tree.lrat: 6f5c337cbca5ce267297a370b4d52a6149a93d8aa0740cff43a8239b61e405f8
- sources/cub12.g6: 21bab16fbf7db826928315b9ca1d64684c0b1f7014b02fab0c6f2fb2f247104b

Exact confirmed scope: The supplied complete core and residual-branch encoding, together with its fully checked LRAT refutation and the published connected cubic census, proves that K_16 has no decomposition into twelve copies of the literal n10=G178 graph in claim.md.

This REPRODUCE verdict makes no independent novelty, current-status or priority claim; those are outside this audit's assignment.

pass: true
