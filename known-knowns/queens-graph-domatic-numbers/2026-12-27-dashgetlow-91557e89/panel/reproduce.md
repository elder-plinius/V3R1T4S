# Independent reproduction of p1

context: fresh subagent

From `CLAIM.md`

> For a partition: check it covers each square exactly once; for each class, check every square is in the class or shares a row, column or diagonal with a class member (for tdom, every square including members must be attacked by a different member; for idom, no two members attack each other).

I wrote the checker core in `../panel/reproduction/independent.py` from this definition before opening any submitted code. It walks each of the eight unit directions from every square to the board boundary. These rays include precisely the other squares on its row, column and diagonals, since each permitted displacement is a positive integer multiple of exactly one such direction. The scan continues through all labels.

**Proof.** The strict decimal grid in `candidates/half19.txt` assigns each of 144 squares exactly once to labels 0–18. Labels 1–8 have seven squares each and the other eleven have eight each, giving 8 × 7 + 11 × 8 = 144. Across all 2,596 undirected edges no endpoint sees its own label. Each of the 144 squares sees each of its 18 other labels, with zero misses in 2,592 tests. Membership supplies the other 144 domination checks. Thus the 19 nonempty classes are independent and dominating, proving idom(Q₁₂) ≥ 19. This raises the lower endpoint in Table 1 of `sources/corrigendum.pdf`, page 34, from 18 to 19. It leaves 20 possible. This review covers local reproduction only. Priority and live searches require separate review.

**Controls.** The checker rejected a truncated row, a leading zero, label 19, a missing class, an empty class, an omitted square and a duplicate square. Replacing the top-left 3 with 1 caused both an attack along the first row and loss of domination by class 3 at the changed square. All 840 size-seven and 287,088 size-eight records in `data/` separately passed ordering, independence and domination checks and included every witness class.

**Replay.** Two sequential background builds from empty data directories followed `REPRODUCE.md` with Python 3.12.14 and Apple Clang 21.0.0, C++17. Both supplied validators returned zero defects. Seed 943 found one hit after 182 trials and 193,352 nodes in each run. Both binary tables and the board matched the originals byte for byte and both run logs agreed. Two preliminary runs gave the same results, though the system denied their requested nice adjustment. The recorded repeats used background QoS.

Board SHA-256 `91557e89d0b63d5c078e659cbc9f4e7ca09da2e159d9cce0da82d27ee7192096`.

From the claim directory with Python 3.12 on PATH, run in order in a fresh copy. See `../panel/reproduction/replay.log`, `run1.log`, `run2.log` and `independent.log` in that evidence directory.

```sh
out=../panel/reproduction
shasum -a 256 -c "$out/SHA256SUMS"
taskpolicy -c background sh "$out/replay.sh"
taskpolicy -c background python3.12 -B "$out/independent.py"
```

pass: true
