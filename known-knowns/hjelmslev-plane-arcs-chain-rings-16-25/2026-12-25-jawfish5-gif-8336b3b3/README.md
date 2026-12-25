# Arcs in projective Hjelmslev planes over chain rings of order 16 and 25: a (567,23)-arc in PHG(2,Z25) (live lower bound m_23(Z25) >= 565)

## What

Claimed scope (one cell only):

> object/Z25_n23_k567_coords.txt lists 567 distinct points of the projective Hjelmslev plane PHG(2,Z25), Z25 = Z/25Z, in canonical right-module coordinates, with at most 23 of them on any line, so m_23(Z25) >= 567, which strictly improves the lower bound m_23(Z25) >= 565 in Table 6 of Honold, Kiermaier and Landjev, arXiv:2409.02099v1 (Sept 2024), as re-fetched on 2026-12-25 at 15:57:54Z.

Status: CONFIRMED_SOLUTION (3/3 independent skeptic passes in panel/reproduce.md, panel/novelty.md, panel/criterion.md, and panel/gate.md).

The projective Hjelmslev plane PHG(2,R) over a chain ring R of length 2 has as points the free rank-1 right submodules of R^3 and as lines the free rank-2 right submodules. A (k,n)-arc is a set of k points with at most n on any line, and m_n(R) is the largest such k. Here Z25 = Z/25Z.

- Object: object/Z25_n23_k567_coords.txt, a header line "# ring=Z25 n=23 k=567 live_LB=565 live_UB=585" followed by 567 lines, each three ring-element codes (sha256 8336b3b312b8217d08162ef65bc826e3d07b635ef8bb28a72ee9b0c37edcf0ed). Encoding: elements are coded by their residues 0..24.
- Canonical form: each point has at least one unit coordinate, and its leftmost unit coordinate equals 1.
- Check: two independently written verifiers, verify-it-yourself/verify_arc.c and verify-it-yourself/verify_arc.py, each build the ring from its definition, check the ring axioms (associativity, both distributive laws, units, radical), enumerate the 775 canonical points and 775 lines, check that the listed points are in range, free, canonical and distinct, and count the arc points on every one of the 775 lines by a . x = 0. Both find max_on_line = 23 <= 23 and k = 567.
- Comparison: 567 > 565, an improvement of 2 over the live lower bound, and 567 <= 585, the published upper bound.
- Label: NUMERICAL (an explicit object checked by two programs).

How it was found, in brief: the plane was built by how-we-built-it/build_planes.py and exported as an incidence file, and a tabu local search in C, how-we-built-it/arc_tabu.c, searched for large (k,23)-arcs by swapping points in and out of a candidate set while penalizing lines with more than 23 points. The search writes its arc as indices into its enumeration of canonical points; how-we-built-it/logs/solver_output_indices_Z25_n23_best.txt is that index list (567 indices, header "567 23"). The coordinate file object/Z25_n23_k567_coords.txt lists the same 567 points in ring coordinates. The search stops on a wall-clock limit. See HOW_WE_FOUND_IT.md and how-we-built-it/BUILD.md.

## Check it yourself

From this folder:

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (needs bash or sh, gcc, python3 and sha256sum). It checks SHA256SUMS, compiles the C verifier fresh with gcc -O2 -Wall -Wextra into a temporary folder, has both verifiers accept the object, and runs tightened negative controls on both verifiers: (a) a duplicate point, (b) a non-canonical point and a non-free point, (c) an added point that puts more than 23 arc points on a line, (d) the arc truncated to 565 points, which fails k > 565, and (e) an out-of-range ring element and a malformed line. Every copy into the temporary folder is checked with cmp before and after the mutations, and each rejection must exit with status 1 and print the exact rejection line. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | table value | this package | fetched (UTC) |
|---|---|---|---|---|
| Honold, Kiermaier, Landjev, arXiv:2409.02099v1, Table 6 (source https://arxiv.org/src/2409.02099) | m_23(Z25), lower bound | 565 | 567 | 2026-12-25T15:57:54Z |
| Honold, Kiermaier, Landjev, arXiv:2409.02099v1, Table 6 | m_23(Z25), upper bound | 585 | 567 | 2026-12-25T15:57:54Z |
| Kiermaier, online table https://www.algorithm.uni-bayreuth.de/en/research/Coding_Theory/PHG_arc_table/index.html (last modified 16 Jun 2021) | u = 23, best known size | 566 | 567 | 2026-12-25T15:58:18Z |

Fetch record: the-record-we-beat/TABLE_SNAPSHOT.md.

## Not claimed

- No exact value of m_23(Z25) and no improved upper bound.
- No claim that 567 is the largest arc this search method can reach; the local search is heuristic.
- No other cell is claimed in this package. In particular m_14(S4), m_14(T4), m_23(S5) and every other cell of this target are not claimed here; one object or table cell per claim. This package contains one object and claims only m_23(Z25) >= 567.
- Nothing beyond the confirmed scope quoted under "## What" and in the panel verdict below.

## Credits

- Credit: jawfish5-gif, with AI assistance from Grok Bot (Newton).
- Thomas Honold, Michael Kiermaier and Ivan Landjev, "New Results on Arcs in Projective Hjelmslev Planes over Small Chain Rings", arXiv:2409.02099 (Sept 2024), whose Tables 5-6 give the bounds compared against: https://arxiv.org/abs/2409.02099
- Michael Kiermaier, online table "Arcs in the projective Hjelmslev Planes": https://www.algorithm.uni-bayreuth.de/en/research/Coding_Theory/PHG_arc_table/index.html
- V3R1T4S kit (target bank, panel protocol, checker gate): https://github.com/elder-plinius/V3R1T4S

## AI disclosure

This claim, its search program, checkers and text were produced by jawfish5-gif with AI assistance from Grok Bot (Newton).

## Three-Skeptic Panel Verdict

All three independent skeptics (`panel/reproduce.md`, `panel/novelty.md`, `panel/criterion.md`) passed on 2026-12-25 and `panel/gate.md` records `status: CONFIRMED_SOLUTION`.

**Confirmed scope (verbatim from `panel/criterion.md` and `panel/gate.md`):**

> Main win, one cell only: object/Z25_n23_k567_coords.txt lists 567 distinct canonical points of the projective Hjelmslev plane PHG(2,Z25), Z25 = Z/25Z, with at most 23 of them on any of the 775 lines, so m_23(Z25) >= 567, which strictly improves both the live lower bound m_23(Z25) >= 565 in Table 6 of Honold, Kiermaier and Landjev, arXiv:2409.02099v1 (re-fetched by this skeptic on 2026-12-25 at 16:07:21Z) and Kiermaier's older online value 566 for the same cell (re-fetched 16:07:22Z), and does not exceed the published upper bound 585; this is not an exact value or an improved upper bound, and no other cell is claimed.

