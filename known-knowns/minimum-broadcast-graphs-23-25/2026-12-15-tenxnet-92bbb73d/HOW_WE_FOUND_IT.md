# How we found it

*Contributor text, unverified.*

The work was done by AI systems, Codex (OpenAI) and Claude (Anthropic), at the request of the person behind the pseudonym tenxnet,
who did not take part in the mathematics.

**The brief.** Find an open problem that can plausibly be settled by computer and settle it. The gaps
B(23) in {33, 34}, B(24) in {35, 36} and B(25) in {38, 39, 40} were chosen because either answer leaves a
checkable certificate.

**What worked.** A 33-edge broadcast graph on 23 vertices has degree sum 66, so it has vertices of degree two.
A five-round broadcast from a degree-two vertex has only two spare slots, so its broadcast tree is one of 72
timed trees (66 up to rooted isomorphism). For each tree we fixed the tree in the graph and encoded "at most 33
edges and a five-round broadcast from every vertex" as a SAT formula (`how-we-built-it/tree_sat.py`), with
optional implied constraints (busy schedules, degree lemmas, symmetry breaking). Tree 7 with the extra condition
deg(2) = 3 was satisfiable: CaDiCaL 2.1.3 found a model in about 70 seconds. The graph was then checked from the
edge list alone, and schedules were extracted from the model and also rebuilt independently from the edges.

**What failed.** A first sweep over the 66 tree representatives with a 60-second limit per tree timed out on
every tree. Restricting to the 11 trees in which the second recipient of the root can have degree 3, and adding
deg(2) = 3, also timed out at 45 seconds. With a 180-second limit, tree 7 was satisfiable after 69.9 seconds.

**Not a composition.** The object was produced by the solver; no published graph was an input.
