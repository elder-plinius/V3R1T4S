context: fresh native Codex subagent

## Mathematical reproduction

> The specified generator matrices over GF(4) give A_4(7,4;3) >= 67034 by pairwise subspace distance at least four.

The fixed family in `codes/hk4.json` meets this bound. Its SHA-256 is `e0da1881c4acba5c06f421203d1c6ad3e7e5fd8faf6f26a638ba9b1ae165b02e`. I used the definition in `CLAIM.md`, “for every pair compute dim(U cap W) = 2k - rank([U;W]) <= k - d/2”. For k = 3 and d = 4 this excludes every repeated two-dimensional subspace. I wrote and ran the independent check from the definition, `REPRODUCE.md` and the saved data before inspecting the supplied code.

I obtained **67,034 distinct planes of rank three**. Projection onto the first three coordinates separates 49,216 graphs, 17,595 planes with a right point and 223 planes with a right line. The minimum distance is exactly four.

## Reconstruction and exhaustive intersection test

I tabulated binary polynomials modulo z²+z+1, then used the packed relation for the fourth power with f = 25. Successive powers of packed element 5 ran through all 255 nonzero elements of K and returned to 1. This proves the quotient is a field. The span of [1, 4, 16] has 64 elements and equals the entire zero set of the trace x + x^q + x^(q²) + x^(q³). I normalized points at their first nonzero digit, least significant first. All 85 sorted right points had a valid choice from 16 options, with 7 distinct indices selected.

Graph matrices already have the identity on the left. Every E matrix was in reduced row echelon form. For every other matrix the two left generators were reduced, and I cleared the pivot of the normalized right point from both images. I checked distinct reduced triples within each right point. Different right points give different kernels of projection. The 68 core rows and one choice per point each supply q−1 scalars.

Every two-space has left projection rank two, one or zero. I checked all three cases.

* **Two.** Distinct binomials differ by a nonzero polynomial of degree at most q, so they cannot agree at all q² elements of a left two-space. For B nonzero a nonzero kernel vector u of Ax + Bx^q fixes A/B = −u^q/u. Equal ratios are equivalent to base-field proportionality since the q-Frobenius fixes exactly the base field. I counted 64 ratios from points outside W and 16,320 deletions. The 256 scalar graphs with B = 0 remain pairwise disjoint except for zero.

  For each core and option row I embedded a,b in W and checked D = δ(a,b) nonzero. For every base pair t,s I verified w = u + sa − tb lies outside W and δ(w,a) = D(x+t), δ(w,b) = D(y+s). Alternation gives these signs and the q² shifts exhaust all complements to the right point. Each shifted restriction scaled by rc therefore comes from a deleted graph, distinct on the left two-space from every retained graph. For two such complements to agree their reduced left bases must coincide. Since x+t never vanished, I keyed each by that basis and (y+s)/(x+t), invariant under right scaling. All 1,344 keys were distinct. With identical key, equality of the first image forces the same rc, hence the same normalized r and scalar c. E has left rank one.
* **One.** The two-space contains a right point r. Divide right coordinates by r. Its reduced key is the normalized left point p and the unique image representative with constant digit zero, obtained by dropping that digit modulo the span of 1. I formed all q+1 projected points for every row and retained each nonzero scalar separately. All 1,020 core keys were distinct. Each option had q²−1 distinct keys disjoint from the core. Only one option occurs at a given r. For every E row and every r on its line R, I tested all q cosets of R divided by r modulo the base field, including zero. None of the 4,460 tests matched the core or the option selected there. All 1,115 E pairs (p,r) were distinct, ruling out E collisions at this rank.
* **Zero.** A wholly right two-space must be the full right line of an E row. Every reduced right line was unique.

This rules out shared two-spaces and duplicates without sampling. I also computed the exact stacked ranks by counting incidences at every projective point. At (p,v) with p normalized, each B fixes one graph coefficient A. Each deleted ratio removes one graph for every nonzero v and none for zero because its kernel meets W only at zero. For each applicable core row and nonzero v there are q incidences. Indeed v = rc(f(p)+h) has one rc for each base h, since the image f(p) is nonzero modulo the base field. I enumerated the selected options and E incidences directly. At right points I counted all planes with that right point plus E lines through it.

There were 1,407,714 incidences over 5,461 points, equal to M(q²+q+1). Each intersecting pair now contributes at exactly one point. Summing binomial(n,2) over point multiplicities n gives **180,828,218 pairs of rank five**. The remaining **2,065,916,843 pairs have rank six**, accounting for all 2,246,745,061 unordered pairs.

## Repeatability and comparison

I checked the field, deletion rule and generator expressions in `code/expand.py` against this reconstruction. The graph block was verified algebraically. For the remaining rows I obtained SHA-256 `88e3bc000122158c69e5bcc0629c45b761906a73059d86ed04a50cd8c592c938` over the reduced triples in expansion order, each row packed as a little-endian unsigned 32-bit integer. Two runs with different hash seeds agreed on the counts and digest. Both runs of `python3 -B code/audit.py` also agreed.

The SHA-256 of `table-snapshot.html` matches `RECORD.md`. Its 2026-03-15 capture has lower bound 66,828 and upper bound 70,993. The witness improves that saved lower bound by 206 and stays below the upper bound. The recorded comparison value equals q⁸ + q⁵ + q⁴ + q² − q. This verdict covers the fixed mathematical witness and the saved comparison. The supplied files do not establish that the capture is the latest or that the cited and newer literature contain no stronger value.

pass: true
