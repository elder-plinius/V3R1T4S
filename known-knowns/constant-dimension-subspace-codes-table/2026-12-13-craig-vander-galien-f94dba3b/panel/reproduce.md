context: fresh native Codex subagent

## Mathematical reproduction

> The specified generator matrices over GF(7) give A_7(7,4;3) >= 5785333 by pairwise subspace distance at least four.

The fixed family in `codes/hk7.json` meets this bound. Its SHA-256 is `f94dba3b7cf055fca4e8998dbf87e30c89e607338684f17ee4475758c3090d25`. I used the definition in `CLAIM.md`, “for every pair compute dim(U cap W) = 2k - rank([U;W]) <= k - d/2”. For k = 3 and d = 4 this excludes every repeated two-dimensional subspace. I wrote and ran the independent check from the definition, `REPRODUCE.md` and the saved data before inspecting the supplied code.

I obtained **5,785,333 distinct planes of rank three**. Projection onto the first three coordinates separates 4,941,601 graphs, 842,400 planes with a right point and 1,332 planes with a right line. The minimum distance is exactly four.

## Reconstruction and exhaustive intersection test

I tabulated residues modulo 7, then used the packed relation for the fourth power with f = 10. Successive powers of packed element 16 ran through all 2,400 nonzero elements of K and returned to 1. This proves the quotient is a field. The span of [7, 49, 344] has 343 elements and equals the entire zero set of the trace x + x^q + x^(q²) + x^(q³). I normalized points at their first nonzero digit, least significant first. All 400 sorted right points had a valid choice from 49 options, with 8 distinct indices selected.

Graph matrices already have the identity on the left. Every E matrix was in reduced row echelon form. For every other matrix the two left generators were reduced, and I cleared the pivot of the normalized right point from both images. I checked distinct reduced triples within each right point. Different right points give different kernels of projection. The 350 core rows and one choice per point each supply q−1 scalars.

Every two-space has left projection rank two, one or zero. I checked all three cases.

* **Two.** Distinct binomials differ by a nonzero polynomial of degree at most q, so they cannot agree at all q² elements of a left two-space. For B nonzero a nonzero kernel vector u of Ax + Bx^q fixes A/B = −u^q/u. Equal ratios are equivalent to base-field proportionality since the q-Frobenius fixes exactly the base field. I counted 343 ratios from points outside W and 823,200 deletions. The 2,401 scalar graphs with B = 0 remain pairwise disjoint except for zero.

  For each core and option row I embedded a,b in W and checked D = δ(a,b) nonzero. For every base pair t,s I verified w = u + sa − tb lies outside W and δ(w,a) = D(x+t), δ(w,b) = D(y+s). Alternation gives these signs and the q² shifts exhaust all complements to the right point. Each shifted restriction scaled by rc therefore comes from a deleted graph, distinct on the left two-space from every retained graph. For two such complements to agree their reduced left bases must coincide. Since x+t never vanished, I keyed each by that basis and (y+s)/(x+t), invariant under right scaling. All 19,551 keys were distinct. With identical key, equality of the first image forces the same rc, hence the same normalized r and scalar c. E has left rank one.
* **One.** The two-space contains a right point r. Divide right coordinates by r. Its reduced key is the normalized left point p and the unique image representative with constant digit zero, obtained by dropping that digit modulo the span of 1. I formed all q+1 projected points for every row and retained each nonzero scalar separately. All 16,800 core keys were distinct. Each option had q²−1 distinct keys disjoint from the core. Only one option occurs at a given r. For every E row and every r on its line R, I tested all q cosets of R divided by r modulo the base field, including zero. None of the 74,592 tests matched the core or the option selected there. All 10,656 E pairs (p,r) were distinct, ruling out E collisions at this rank.
* **Zero.** A wholly right two-space must be the full right line of an E row. Every reduced right line was unique.

This rules out shared two-spaces and duplicates without sampling. I also computed the exact stacked ranks by counting incidences at every projective point. At (p,v) with p normalized, each B fixes one graph coefficient A. Each deleted ratio removes one graph for every nonzero v and none for zero because its kernel meets W only at zero. For each applicable core row and nonzero v there are q incidences. Indeed v = rc(f(p)+h) has one rc for each base h, since the image f(p) is nonzero modulo the base field. I enumerated the selected options and E incidences directly. At right points I counted all planes with that right point plus E lines through it.

There were 329,763,981 incidences over 137,257 points, equal to M(q²+q+1). Each intersecting pair now contributes at exactly one point. Summing binomial(n,2) over point multiplicities n gives **395,986,570,866 pairs of rank five**. The remaining **16,339,049,496,912 pairs have rank six**, accounting for all 16,735,036,067,778 unordered pairs.

## Repeatability and comparison

I checked the field, deletion rule and generator expressions in `code/expand.py` against this reconstruction. The graph block was verified algebraically. For the remaining rows I obtained SHA-256 `ed2990808569f1eff82d591be8dab6e77446e3427f6e64d4b720ebdb8dddebdb` over the reduced triples in expansion order, each row packed as a little-endian unsigned 32-bit integer. Two runs with different hash seeds agreed on the counts and digest. Both runs of `python3 -B code/audit.py` also agreed.

The SHA-256 of `table-snapshot.html` matches `RECORD.md`. Its 2025-07-18 capture has lower bound 5,784,051 and upper bound 5,902,051. The witness improves that saved lower bound by 1,282 and stays below the upper bound. The recorded comparison value equals q⁸ + q⁵ + q⁴ + q² − q. This verdict covers the fixed mathematical witness and the saved comparison. The supplied files do not establish that the capture is the latest or that the cited and newer literature contain no stronger value.

pass: true
