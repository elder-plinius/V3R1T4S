# Reproduction of the mixed code in dimension eight

context: fresh native Codex subagent

> The matrices in mixed8_6412.txt specify 6,412 distinct subspaces of GF(2)^8 with pairwise subspace distance at least 3, giving A_2(8,3) >= 6412.

I confirmed this fixed witness. I wrote an independent checker before reading the supplied program. I used the definition from `CLAIM.md`.

> d_S = rank(U) + rank(W) - 2(rank(U)+rank(W)-rank([U;W])) >= d.

The SHA-256 of `mixed8_6412.txt` matched `ae968cf7ab2a29c0fdccd438bb28553c331a801214b33ebe99d9a72c00871d35`. I parsed each line as a matrix, including the empty line as the zero space. Binary elimination gave full row rank for each matrix and 6,412 distinct reduced forms. The code contains the zero space, 704 three-spaces, 5,005 four-spaces, 701 five-spaces and the whole ambient space.

I enumerated each span by binary sums of the independent rows. In every unordered pair I counted common vectors, including zero. Each count was a power of two. Its base-two logarithm equals the intersection dimension by the size of a binary vector space. By rank-nullity this is the sum of the two dimensions minus the stacked rank.

| Distance | Pairs |
|---|---:|
| 3 | 149,959 |
| 4 | 1,528,199 |
| 5 | 2,411,537 |
| 6 | 7,633,954 |
| 7 | 4,473,339 |
| 8 | 4,356,678 |

The counts cover all 20,553,666 pairs. The minimum is exactly 3. I inspected and ran `mixed.py` as documented and obtained the same dimensions and distance distribution.

The digest of `table.pdf` matches `RECORD.md`. Table 8.1 gives the interval 5,687 to 9,191. This review establishes the stated lower bound only. Current record status requires separate evidence.

pass: true
