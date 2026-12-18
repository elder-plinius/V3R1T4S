# Reproduction of the binary four-space code in dimension 19

context: fresh native Codex subagent

> The matrices in code.json specify 44,915,822,950,957 distinct four-dimensional subspaces of GF(2)^19 with pairwise subspace distance at least 4, giving A_2(19,4;4) >= 44915822950957.

I confirmed this fixed witness. I wrote an independent checker before reading the supplied programs. The criterion from `CLAIM.md` is “pairwise intersections all have dimension <= k - d/2”. For k = d = 4 the limit is two. Equivalently, no pair shares a three-space.

The SHA-256 of `code.json` matched `6668ba12bb393b94ef835ec0e584fa97a653378f3b599b7eb298a59082ca4fcd`. I checked each front and tail template for range and reduced row echelon form. With front rank r and tail width m = 11, there are w = m − (4 − r) nonpivot tail columns. The free front rows contribute (r−1)w bits. The tail templates are unit rows. I added one bit for each nonpivot tail column to the right of each tail row’s pivot. Each block contributes two to the power of the total free-bit count. The changes preserve all pivot columns and leading positions. Hence every generator is reduced of rank four.

| Type | Blocks | Words | w | Modulus | Rank-one cases |
|---|---:|---:|---:|---:|---:|
| Seed | 5,005 | 42,992,622,632,960 | 11 | 2053 | 30,705 |
| Plane | 9,021 | 1,892,830,674,944 | 10 | 1033 | 15,345 |
| Line | 4,603 | 30,367,118,848 | 9 | 529 | 7,665 |
| Inner | | 2,524,205 | | | |

**Within one block.** Two assignments differ in at least one free entry. Because the pivot columns are an identity, equal vectors require equal coefficient vectors. The intersection is therefore isomorphic to the left kernel of the difference matrix. Rank one would require every active row of the difference to be zero or a single common nonzero value x. For every nonzero w-bit x I checked that x, tx, …, t^(a−1)x are binary linearly independent modulo the specified polynomial, with a = 4 active rows including row zero. I accumulated all subset sums, rejecting any collision. By linearity the row differences Dⱼ satisfy ∑ tʲDⱼ = 0, summing from j = 0 to a−1. A rank-one difference would give a nonempty subset summing to zero. Hence the difference has rank at least two and the intersection has dimension at most two.

**Between blocks.** Project a hypothetical shared three-space to the front eight columns. If the projection has kernel dimension h, the common image has dimension 3−h in both fronts. The exact tail-only subspace of a word is spanned by the tail rows because the front has rank r. I paired each possible front image with every h-element subset of the tail pivots. Every nonzero combination of tail rows leads at its first participating pivot. Thus each pivot of the kernel must occur among the tail pivots of both blocks. I counted 84,096 such pairs for h = 0, 72,353 for h = 1 and 13,809 for h = 2. None repeated across blocks. A shared three-space would force a repetition. No lifted word has a tail-only subspace of dimension three, so none can share a three-space with an inner word.

**Inner words and enumeration.** I decoded the XZ stream and cumulative XOR of little-endian records, checked the range and reduced form of every row, and found 37,863,075 distinct inner three-spaces. I indexed each by its pivot triple and all free bits within that shape. The index has 50,955,971 possible slots. For both front and inner enumeration, a hyperplane is the kernel of a unique nonzero binary linear form. Omit the row of its last nonzero coefficient, adding that row to every earlier row with coefficient one. The remaining rows are reduced and span the kernel. This gives all 15 hyperplanes per four-space, seven per three-space and three per two-space.

These checks cover all 1,008,715,575,680,835,335,902,132,446 unordered pairs by proof and exhaustive incidence checks. Every stacked rank is at least six, which also rules out duplicate words. I checked `word.py` against the definition, including the reverse recurrence for the polynomial sum, and ran the documented `lift.py` check with `inner.cpp`. The counts agree.

The saved `table.html` matches the digest in `RECORD.md` and gives the interval 41,265,315,376,833 to 57,186,057,903,373. This review establishes the stated lower bound only. Current record status requires separate evidence.

pass: true
