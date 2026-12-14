# Reproduction of the binary four-space code in dimension 12

context: fresh native Codex subagent

> The matrices in code.json specify 21,261,465 distinct four-dimensional subspaces of GF(2)^12 with pairwise subspace distance at least 4, giving A_2(12,4;4) >= 21261465.

I confirmed this fixed witness. I wrote an independent checker before reading the supplied programs. The criterion from `CLAIM.md` is “pairwise intersections all have dimension <= k - d/2”. For k = d = 4 the limit is two. Equivalently, no pair shares a three-space.

The SHA-256 of `code.json` matched `f8b3e0dbfb76f7856ff63a3fdef36c9159a98ce212efdf589b476f27eef68b84`. I checked each front and tail template for range and reduced row echelon form. With front rank r and tail width m = 4, there are w = m − (4 − r) nonpivot tail columns. The free front rows contribute (r−1)w bits. The tail is fixed, so each block contributes 2^((r−1)w) words. The changes preserve all pivot columns and leading positions. Hence every generator is reduced of rank four.

| Type | Blocks | Words | w | Modulus | Rank-one cases |
|---|---:|---:|---:|---:|---:|
| Seed | 5,005 | 20,500,480 | 4 | 19 | 225 |
| Plane | 11,707 | 749,248 | 3 | 11 | 49 |
| Line | 2,934 | 11,736 | 2 | 7 | 9 |
| Inner | | 1 | | | |

**Within one block.** Two assignments differ in at least one free entry. Because the pivot columns are an identity, equal vectors require equal coefficient vectors. The intersection is therefore isomorphic to the left kernel of the difference matrix. Rank one would require every active row of the difference to be zero or a single common nonzero value x. For every nonzero w-bit x I checked that x, tx, …, t^(a−1)x are binary linearly independent modulo the specified polynomial, with a = r active rows including row zero. I accumulated all subset sums, rejecting any collision. By linearity the row differences Dⱼ satisfy ∑ tʲDⱼ = 0, summing from j = 0 to a−1. A rank-one difference would give a nonempty subset summing to zero. Hence the difference has rank at least two and the intersection has dimension at most two.

**Between blocks.** Project a hypothetical shared three-space to the front eight columns. If the projection has kernel dimension h, the common image has dimension 3−h in both fronts. The exact tail-only subspace of a word is spanned by the tail rows because the front has rank r. I paired each possible front image with every h-dimensional subspace of the fixed tail span. I counted 86,782 such pairs for h = 0, 90,751 for h = 1 and 8,802 for h = 2. None repeated across blocks. A shared three-space would force a repetition. No lifted word has a tail-only subspace of dimension three, so none can share a three-space with an inner word.

**Inner words and enumeration.** I decoded the XZ stream and cumulative XOR of little-endian records, checked the range and reduced form of every row, and found 15 distinct inner three-spaces. I indexed each by its pivot triple and all free bits within that shape. The index has 15 possible slots. For both front and inner enumeration, a hyperplane is the kernel of a unique nonzero binary linear form. Omit the row of its last nonzero coefficient, adding that row to every earlier row with coefficient one. The remaining rows are reduced and span the kernel. This gives all 15 hyperplanes per four-space, seven per three-space and three per two-space.

These checks cover all 226,024,936,342,380 unordered pairs by proof and exhaustive incidence checks. Every stacked rank is at least six, which also rules out duplicate words. I checked `word.py` against the definition, including the reverse recurrence for the polynomial sum, and ran the documented `lift.py` check with `inner.cpp`. The counts agree.

The saved `table.html` matches the digest in `RECORD.md` and gives the interval 19,676,797 to 27,222,741. This review establishes the stated lower bound only. Current record status requires separate evidence.

pass: true
