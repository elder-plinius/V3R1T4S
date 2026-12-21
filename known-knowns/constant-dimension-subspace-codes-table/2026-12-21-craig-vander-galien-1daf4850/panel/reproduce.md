# REPRODUCE Panel Report: A_2(8,4;3) >= 1353

context: fresh native Gemini subagent

## 1. Mathematical Definitions

Let $\mathbb{F}_2^8 = \mathrm{GF}(2)^8$ be the 8-dimensional vector space over $\mathrm{GF}(2)$, and let $\mathcal{G}_q(n, k)$ denote the Grassmannian of all $k$-dimensional subspaces of $\mathbb{F}_q^n$.

For two $k$-dimensional subspaces $U, W \in \mathcal{G}_q(n, k)$, the subspace distance is defined as:

$$d_S(U, W) = \dim(U + W) - \dim(U \cap W) = \dim(U) + \dim(W) - 2\dim(U \cap W) = 2k - 2\dim(U \cap W).$$

The quantity $A_q(n, d; k)$ is the maximum cardinality $|\mathcal{C}|$ of a constant-dimension subspace code $\mathcal{C} \subseteq \mathcal{G}_q(n, k)$ such that $d_S(U, W) \ge d$ for all distinct $U, W \in \mathcal{C}$.

For $q = 2$, $n = 8$, $d = 4$, and $k = 3$:
- $A_2(8, 4; 3)$ is the maximum size of a set $\mathcal{C}$ of 3-dimensional subspaces of $\mathrm{GF}(2)^8$ such that for all distinct $U, W \in \mathcal{C}$, $d_S(U, W) = 6 - 2\dim(U \cap W) \ge 4$.
- Equivalently, every unordered pair of distinct codewords $U, W \in \mathcal{C}$ satisfies $\dim(U \cap W) \le 1$.
- Since each 3-dimensional subspace over $\mathrm{GF}(2)$ contains $(2^3 - 1)/(2 - 1) = 7$ distinct 2-dimensional subspaces, the condition $\dim(U \cap W) \le 1$ for all distinct $U, W \in \mathcal{C}$ is equivalent to all $7|\mathcal{C}|$ two-dimensional subspaces contained in the codewords of $\mathcal{C}$ being pairwise distinct.

## 2. Independent Verification From First Principles

Before reading `REPRODUCE.md`, `verify_a2_843.py`, or `certificate.py`, an independent Python 3 checker was written from scratch outside `claim/` and executed directly on `codewords.txt` (running Python 3.15.3).

### Checks performed and results on `codewords.txt`

- File size and digest: `36,531` bytes, SHA-256 `1daf4850ef42ceb6daf428554af202344f83859412b4fcf272f6ce150cee6510` (matches `CLAIM.md`).
- Exact syntax and line count: `1,353` lines, Unix LF endings only (no CR bytes, trailing LF present), every line matching `^[01]{8} [01]{8} [01]{8}$` (three 8-bit binary rows separated by single spaces).
- Rank and distinctness via RREF over $\mathrm{GF}(2)$: all `1,353` generator matrices have exact rank `3` (`8` distinct vectors in the span of each matrix, `7` nonzero), and all `1,353` reduced row echelon forms are pairwise distinct.
- Two-dimensional subspaces: every codeword contains exactly `7` distinct 2-dimensional subspaces, yielding `7 * 1,353 = 9,471` pairwise distinct 2-dimensional subspaces with `0` collisions.
- Exhaustive all-pairs check over all `1,353 * 1,352 / 2 = 914,628` unordered pairs (no sampling), computed independently by both (a) 256-bit vector-set intersection cardinality `|U cap W| = 2^dim(U cap W)` and (b) direct $\mathrm{GF}(2)$ Gaussian elimination rank of the stacked $6 \times 8$ matrix `[RREF(U); RREF(W)]` via `dim(U cap W) = 6 - rank(U + W)`:
  - `dim(U cap W) = 0` (`d_S = 6`): `743,331` pairs
  - `dim(U cap W) = 1` (`d_S = 4`): `171,297` pairs
  - `dim(U cap W) = 2` (`d_S = 2`): `0` pairs
  - `dim(U cap W) = 3` (`d_S = 0`): `0` pairs
  - Total pairs verified: `743,331 + 171,297 = 914,628`
  - Mismatches between vector-intersection count and $6 \times 8$ rank formula: `0`
  - Minimum subspace distance: `4`
- Double-counting cross-check: all `255` nonzero vectors of $\mathrm{GF}(2)^8$ are covered, with point multiplicities $n_v \in [28, 38]$, and $\sum_{v \neq 0} \binom{n_v}{2} = 171,297$, matching the exact count of `dim(U cap W) = 1` pairs.

Exact output of the independent verifier:

```text
=== INDEPENDENT VERIFICATION RESULT ===
label: codewords.txt
bytes: 36531
sha256: 1daf4850ef42ceb6daf428554af202344f83859412b4fcf272f6ce150cee6510
lines: 1353
parsed: 1353
distinct_subspaces: 1353
distinct_two_spaces: 9471
two_space_collisions: 0
total_pairs: 914628
dim_hist: {0: 743331, 1: 171297}
min_subspace_distance: 4
point_pair_sum: 171297
nonzero_points_covered: 255
point_degree_min: 28
point_degree_max: 38
rank_crosscheck_mismatches: 0
passed: True
errors: []
```

### Negative (corruption) test

A single bit in the middle of a temporary copy of `codewords.txt` (line 677, column 14, inside the second 8-bit row, flipped `1 -> 0`) was mutated and passed to the same independent verifier. The checker rejected the corrupted copy:

```text
=== CORRUPTION TEST RESULT ===
label: corrupted (line 677, col 14: 1->0)
bytes: 36531
sha256: 255f9b816c7ababb430daa9643d57d32bbeaf589534a51d9bd7301e90bd071db
lines: 1353
parsed: 1353
distinct_subspaces: 1353
distinct_two_spaces: 9466
two_space_collisions: 5
total_pairs: 914628
dim_hist: {0: 743337, 1: 171286, 2: 5}
min_subspace_distance: 2
point_pair_sum: 171301
nonzero_points_covered: 255
point_degree_min: 28
point_degree_max: 39
rank_crosscheck_mismatches: 0
passed: False
errors: ['5 two-space collisions detected', '5 pairs violate dim(U cap W) <= 1 (dim2=5, dim3=0, first=[(104, 677, 2), (388, 677, 2), (527, 677, 2), (677, 1237, 2), (677, 1292, 2)])']
```

## 3. Author Code Inspection and Reproduction Commands

After the independent check passed, `REPRODUCE.md`, `verify_a2_843.py`, `certificate.py`, and `RECORD.md` were read and inspected.

- `verify_a2_843.py` checks line format (`^[01]{8} [01]{8} [01]{8}$`), RREF rank 3, pairwise distinctness of all subspaces and all 7 two-spaces per subspace, expected size, and all `M*(M-1)/2` unordered pairs using 256-bit masks of nonzero vectors (raising `ValueError` on any intersection with more than one nonzero vector). Tested against the same 1-bit corrupted copy, `verify_a2_843.py` exited with status `1` and raised `ValueError: line 677: shared 2-dimensional subspace (67, 166, 229)`.
- `certificate.py` generates the code as a union of 23 orbits under the linear automorphism `advance` of $\mathrm{GF}(2)^8$ (multiplication by $x \bmod (x^6 + x + 1)$ on the low 6 bits of order 63, and by $x \bmod (x^2 + x + 1)$ on the high 2 bits of order 3, generating a cyclic group $C_{63} \le \mathrm{GL}(8, 2)$): 21 orbits of length 63, 1 orbit of length 9, and 1 orbit of length 21 ($21 \times 63 + 9 + 21 = 1,353$). It verifies exact orbit closure, 1,353 distinct planes, and pairwise disjointness of all $\binom{7}{2} = 21$ unordered pairs of nonzero vectors per plane (which over $\mathrm{GF}(2)$ is equivalent to no two planes sharing a 2-dimensional subspace, giving $21 \times 1,353 / 3 = 9,471$ distinct lines).

### Exact execution of `REPRODUCE.md` commands

1. `python3 -I verify_a2_843.py codewords.txt 1353` (exit `0`):
```text
planes 1353 rank 3 distinct_lines 9471
pairs 914628 dim_cap_0 743331 dim_cap_1 171297 min_distance 4
```
2. `python3 -I certificate.py` (exit `0`):
```text
Verified 1353 distinct planes and 9471 distinct lines.
Minimum subspace distance is at least four.
```
3. `python3 -I certificate.py --emit | cmp - codewords.txt`: exit `0` (empty output; byte-for-byte identical).

All outputs match the expected outputs in `REPRODUCE.md` and the independent verifier counts exactly.

### Determinism and checksums

Three consecutive runs of `python3 -I certificate.py --emit | shasum -a 256` produced identical digests:

```text
1daf4850ef42ceb6daf428554af202344f83859412b4fcf272f6ce150cee6510  -
1daf4850ef42ceb6daf428554af202344f83859412b4fcf272f6ce150cee6510  -
1daf4850ef42ceb6daf428554af202344f83859412b4fcf272f6ce150cee6510  -
```

Verified sizes and SHA-256 digests of files in `claim/`:
- `codewords.txt`: `36,531` bytes, `1,353` lines, SHA-256 `1daf4850ef42ceb6daf428554af202344f83859412b4fcf272f6ce150cee6510` (matches `CLAIM.md`)
- `certificate.py`: `2,730` bytes, `91` lines, SHA-256 `a43f72a0fe6df99d50e1a107050344291afeb3452af7a7c2a8910cd3c4815487` (matches `CLAIM.md`)
- `verify_a2_843.py`: `4,733` bytes, SHA-256 `02174ad88bc0d52dfe61258f6624d1612dd504c2470dd2e1445d1a7bc8b99c00`
- `bayreuth_2_8_4_3.html`: `19,635` bytes, SHA-256 `672a630e425257c98adca2de6d5fffcca9fe893aa78704ce15a1666afdb5e324` (matches `RECORD.md`; contains bounds `1326` and `1493`)
- `arxiv_2112_11766_abs.html`: `38,689` bytes, SHA-256 `24723303e32759e552581a62d1225c82e1632f1df345be55454c90db8b129dd6` (matches `RECORD.md`)

## 4. Verdict

Every mathematical property of the claimed witness (`1,353` distinct 3-dimensional subspaces of $\mathrm{GF}(2)^8$, all `9,471` 2-dimensional subspaces distinct, all `914,628` unordered pairs having $\dim(U \cap W) \le 1$ and $d_S(U, W) \ge 4$), the negative corruption check, byte-for-byte deterministic reconstruction via `certificate.py --emit`, and all recorded checksums and reproduction commands passed with zero mismatches.

pass: true
