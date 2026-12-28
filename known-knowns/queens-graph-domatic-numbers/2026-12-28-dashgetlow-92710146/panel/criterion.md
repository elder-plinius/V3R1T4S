# Criterion review

context: fresh subagent

confirmed_scope: The ordinary domatic number of the 13 by 13 queens graph is exactly 22.

**Decision.** This earns named partial win **p3** in `../claim/data/target.json`. Its “any” permits one invariant. The full criterion and p1 and p2 concern six pairs through order 12. No such pair is settled here.

**Lower bound.** I independently checked all 169 locations in `../claim/board.txt` for a single valid label and all 3,718 closed-neighborhood requirements. There are eight classes of seven, thirteen of eight and one of nine. The board has 39 same-class edges and 102 vertices without a same-class neighbor. This proves ordinary domination only.

**Upper bound.** My separate search in `criterion-files/census.cpp` takes the earliest occupied square orbit under the eight board symmetries and moves one of its members to its least representative. It leaves the other members available. For each uncovered square chosen as a branch point, every completion has a first available queen covering it. The search excludes only earlier choices at that branch and the chosen queen itself. The final queen must cover all residual holes. Early completion would trigger an assertion at any depth below seven. Expanding all resulting sets by the symmetries gives exactly the same 288 labelled dominating seven-sets as both submitted lists. This does not assume a symmetric partition.

All 288 meet the 13 marked squares of encoding A, with 168, 100 and 20 sets hitting one, two and three marks respectively. Thus at most 13 disjoint classes have size seven. All others have size at least eight. For every k, a partition requires at least 8k − 13 squares, already 171 at k = 23. No assumption of an upper limit on individual class sizes is needed.

**Certificate check.** The extra clauses matter because the 23-class formulas already contradict themselves by unit propagation. Their geometric justification is essential. Any partition has at least 8k − 169 seven-classes. Selecting those classes supplies distinct increasing earliest marks for A and pairwise disjoint supports for B, at most one per common-square group. True subtree counts truncated to the required threshold satisfy B’s count clauses. The underlying closed-neighborhood or line clauses still enforce a partition. Signed board hints merely rename literal polarities. My `criterion-files/check.py` regenerated A at both thresholds byte for byte, independently found both unit conflicts, reran CaDiCaL on both encodings, checked both complete SAT models against all clauses and the board at 22, and verified both archived and fresh DRAT proofs with drat-trim at 23. Results are in `criterion-files/checked.txt`. From `criterion-files/`, compile with `clang++ -O3 -std=c++17 census.cpp -o census`, run `./census > sets.txt`, then `python3 -B check.py` with assertions enabled.

**Subsumption.** In the supplied record, the corrigendum ends at 12 and A292192 at 10. PR 1618 gives an independent 21-partition, which I checked as an ordinary lower bound. Its upper bound depends on independence. It cannot preclude 22 ordinary classes. A catalogue of individual seven-sets also gives no partition attaining 22. I found no subsuming result in the supplied material. Live priority is assigned to the separate novelty review.

pass: true
