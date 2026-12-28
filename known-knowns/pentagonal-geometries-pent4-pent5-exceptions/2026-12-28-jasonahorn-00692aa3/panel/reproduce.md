REPRODUCE — pentagonal-geometries-pent4-pent5-exceptions
context: fresh headless Hermes oneshot in an isolated claim copy

I confirm that object/lines.txt is a PENT(4,12) on 41 points with 123 lines. This is an explicit witness, not a search or a bound. I checked the full object.

Definition quoted in CLAIM.md (Forbes, Griggs & Stokes, p. 1): “A pentagonal geometry PENT(k, r) is a partial linear space PLS(k, r) in which for all points x ∈ V , the points not collinear with x are themselves collinear.” I used the exact condition in CLAIM.md: “For every point x, the set of points other than x not collinear with x must be exactly one of the lines.” I wrote and ran review/gram.py before reading either supplied program.

The file has 1356 bytes, SHA256 00692aa37d9c470a8e3a0bd23e1bd8e1c2b021d3dc54db28bcc5c7e8ecf984f2, matching CLAIM.md. All rows are single-space decimal ASCII with LF. The pair (4,12) is an eligible target. In a partial linear space the r lines through x share no other point, giving r(k−1) distinct neighbors. Adding x and the k nonneighbors gives v = 1 + 12·3 + 4 = 41. Counting incidences by points and by lines gives bk = vr = 492, hence b = 123.

I formed a binary incidence matrix A with point rows and one column per file row. All 123 columns are distinct, have weight four and use labels 0 through 40. Over the integers, (AAᵀ)xy counts columns containing both x and y. All 41 diagonal entries are 12. Of all 820 unordered point pairs, 738 occur once and 82 never occur; none occur twice or more. This agrees with 123·C(4,2) = 738 and 2·82 = 41·4. Of all 7503 pairs of lines, 2706 meet once and 4797 are disjoint.

For each x I marked exactly the off-diagonal zeros in its product row and compared that entire indicator vector with every column of A. Each had exactly one match. The complete map to one-based file rows is:

    x = 0 through 32   → x + 1
    x = 33 through 36  → 34  {37,38,39,40}
    x = 37 through 40  → 35  {33,34,35,36}

Thus 41 points use 35 distinct opposite lines. The definition requires one line per point, not distinct images. The full comparison is in review/gram.txt. Taking the complement of the union of all lines through each point independently reproduced every entry (review/replay.py).

The supplied check.py rejects repeated unordered pairs and removes covered neighbors before testing line membership. The independently implemented incidence.cpp checks all line intersections, equivalently excluding repeated point pairs. Disjoint incidence bitsets detect noncollinearity; positive replication excludes self. A common line through all four nonneighbors must equal their set because its width is four. Both methods therefore test equality, not just pairwise collinearity.

Three independent-checker runs gave byte-identical reports. Across two trials with Python 3.14.9 and separate g++ 13.3.0 C++17 -O2 builds, both supplied programs exited zero on the same bytes, with identical respective outputs and identical build hashes. All original hashes were unchanged. See review/gram-repeat.txt, review/replay.txt and review/original.sha256.

Scope: TABLE.md quotes unrestricted Theorem 4.2 listing 12 as a possible exception and records the dated Forbes ORCID, arXiv author and combined literature queries. This reproduction concerns the saved witness, not an independent live priority or table review. No type-A or nonexistence claim is needed.
injection_suspected: false
pass: true
