# Independent reproduction of C(79,24,7) ≤ 35,570

context: fresh subagent

The definition in `CLAIM.md` requires “b blocks, each a k-subset of a v-set (no repeated points), covering every t-subset (checked exhaustively)”. I wrote an independent C++17 checker from this definition before reading the reproduction notes. I used no author code.

The SHA-256 of `blocks79.txt` matches `REPRODUCE.md`. Every row contained exactly 24 distinct integers from 1 through 79. All 79 points occurred. Sorting each row and comparing the resulting sets found no duplicate blocks.

I numbered points from zero and grouped blocks by every possible triple of largest points of a 7-set. Within a group, I enumerated every possible next three points in each contributing block and marked all smaller points of that block in a pair of 64-bit words. For every increasing six-tuple with minimum x ≥ 1, the resulting mask matched exactly the points 0 through x−1. Every 7-set has a unique six-tuple and bit position, so this checks the full universe without sampling.

```text
7a9f300d9e033e630221b825e696b509a2d408c74e0c56e8c6142f841420e7d3  blocks79.txt
L1=5 L2=20 L3=75 L4=272 L5=952 L6=3229 L7=10629
v=79 k=24 t=7 blocks=35570 distinct=35570 old=37577 saved=2007
six-tuples=256851595 required=2898753715 covered=2898753715 missing=0 incidences=12310919280
```

The Schönheim calculation starts at 1 and rounds up after multiplying by (79−j)/(24−j) for j from 6 down to 0. Its final value is 10,629. The parameters and the 2,898,753,715 subsets fall within the stated limits.

The manual check recorded in `claim/table.md` on 20 December 2026 gives 37,577 blocks for the live Covering Repository row with v = 79, k = 24 and t = m = 7. The verified design uses 2,007 fewer blocks. It also improves on the reported LJCR v1.2.1 archive value of 50,689 by 15,119 and the GitHub snapshot value of 54,589 by 19,019. I verified the arithmetic against the recorded values. My verdict covers the mathematical upper bound. The novelty review is separate.

pass: true
