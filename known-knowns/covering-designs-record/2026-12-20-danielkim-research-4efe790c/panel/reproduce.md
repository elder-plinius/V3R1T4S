# Independent reproduction of C(80,24,7) ≤ 36,690

context: fresh subagent

The definition in `CLAIM.md` requires “b blocks, each a k-subset of a v-set (no repeated points), covering every t-subset (checked exhaustively)”. I wrote an independent C++17 checker from this definition before reading the reproduction notes. I used no author code.

The SHA-256 of `blocks.txt` matches `REPRODUCE.md`. Every row contained exactly 24 distinct integers from 1 through 80. All 80 points occurred. Sorting each row and comparing the resulting sets found no duplicate blocks.

I numbered points from zero and grouped blocks by every possible triple of largest points of a 7-set. Within a group, I enumerated every possible next three points in each contributing block and marked all smaller points of that block in a pair of 64-bit words. For every increasing six-tuple with minimum x ≥ 1, the resulting mask matched exactly the points 0 through x−1. Every 7-set has a unique six-tuple and bit position, so this checks the full universe without sampling.

```text
1abd99bdfc3c65986366b839e2564b7af8bfddb130aac1efd3a8eba1c36ad045  blocks.txt
L1=5 L2=20 L3=76 L4=279 L5=990 L6=3401 L7=11337
v=80 k=24 t=7 blocks=36690 distinct=36690 old=41691 saved=5001
six-tuples=277962685 required=3176716400 covered=3176716400 missing=0 incidences=12698555760
```

The Schönheim calculation starts at 1 and rounds up after multiplying by (80−j)/(24−j) for j from 6 down to 0. Its final value is 11,337. The parameters and the 3,176,716,400 subsets fall within the stated limits.

The manual check recorded in `claim/table.md` on 20 December 2026 gives 41,691 blocks for the live Covering Repository row with v = 80, k = 24 and t = m = 7. The verified design uses 5,001 fewer blocks. It also improves on the reported LJCR v1.2.1 archive value of 56,255 by 19,565 and the GitHub snapshot value of 58,602 by 21,912. I verified the arithmetic against the recorded values. My verdict covers the mathematical upper bound. The novelty review is separate.

pass: true
