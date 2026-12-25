# Arcs in projective Hjelmslev planes over chain rings of order 16 and 25: a (222,14)-arc in PHG(2,T4) (live lower bound m_14(T4) >= 219)

## What

Claimed scope (one cell only):

> object/T4_n14_k222_coords.txt lists 222 distinct points of the projective Hjelmslev plane PHG(2,T4), T4 = F4[X; a->a^2]/(X^2), the skew ring, in canonical right-module coordinates, with at most 14 of them on any line, so m_14(T4) >= 222, which strictly improves the lower bound m_14(T4) >= 219 in Table 5 of Honold, Kiermaier and Landjev, arXiv:2409.02099v1 (Sept 2024), as re-fetched on 2026-12-25 at 15:57:54Z.

Status: CONFIRMED_SOLUTION (3/3 independent skeptic passes in panel/reproduce.md, panel/novelty.md, panel/criterion.md, and panel/gate.md).

The projective Hjelmslev plane PHG(2,R) over a chain ring R of length 2 has as points the free rank-1 right submodules of R^3 and as lines the free rank-2 right submodules. A (k,n)-arc is a set of k points with at most n on any line, and m_n(R) is the largest such k. Here T4 = F4[X; a->a^2]/(X^2), the skew ring.

- Object: object/T4_n14_k222_coords.txt, a header line "# ring=T4 n=14 k=222 live_LB=219 live_UB=228" followed by 222 lines, each three ring-element codes (sha256 5d0f98b4a0ad3aeac777e00fd743f04467a48ca2ad0e37da6381ecfcac477639). Encoding: an element code a + 4*b means a + b*X, with a, b in F4 = {0, 1, w, w+1} coded 0, 1, 2, 3.
- Canonical form: each point has at least one unit coordinate, and its leftmost unit coordinate equals 1. T4 is skew (X*a = a^2*X): points are free rank-1 right submodules, a point is scaled on the right to put its leftmost unit coordinate equal to 1, and a line is {x : a.x = 0} with the coefficients a on the left. Both verifiers print X*w and w*X to show the two sides differ.
- Check: two independently written verifiers, verify-it-yourself/verify_arc.c and verify-it-yourself/verify_arc.py, each build the ring from its definition, check the ring axioms (associativity, both distributive laws, units, radical), enumerate the 336 canonical points and 336 lines, check that the listed points are in range, free, canonical and distinct, and count the arc points on every one of the 336 lines by a . x = 0. Both find max_on_line = 14 <= 14 and k = 222.
- Comparison: 222 > 219, an improvement of 3 over the live lower bound, and 222 <= 228, the published upper bound.
- Label: NUMERICAL (an explicit object checked by two programs).

How it was found, in brief: the plane was built by how-we-built-it/build_planes.py and exported as an incidence file, and a tabu local search in C, how-we-built-it/arc_tabu.c, searched for large (k,14)-arcs by swapping points in and out of a candidate set while penalizing lines with more than 14 points. The search writes its arc as indices into its enumeration of canonical points; how-we-built-it/logs/solver_output_indices_T4_n14.txt is that index list (222 indices, header "222 14"). The coordinate file object/T4_n14_k222_coords.txt lists the same 222 points in ring coordinates. The search stops on a wall-clock limit. See HOW_WE_FOUND_IT.md and how-we-built-it/BUILD.md.

## Check it yourself

From this folder:

    bash verify-it-yourself/run_checks.sh

Expected last line: PASS. A few seconds on a laptop (needs bash or sh, gcc, python3 and sha256sum). It checks SHA256SUMS, compiles the C verifier fresh with gcc -O2 -Wall -Wextra into a temporary folder, has both verifiers accept the object, and runs tightened negative controls on both verifiers: (a) a duplicate point, (b) a non-canonical point and a non-free point, (c) an added point that puts more than 14 arc points on a line, (d) the arc truncated to 219 points, which fails k > 219, and (e) an out-of-range ring element and a malformed line. Every copy into the temporary folder is checked with cmp before and after the mutations, and each rejection must exit with status 1 and print the exact rejection line. See RUN_IT_YOURSELF.md and verify-it-yourself/RECEIPTS.md.

## Compared to

| table | cell | table value | this package | fetched (UTC) |
|---|---|---|---|---|
| Honold, Kiermaier, Landjev, arXiv:2409.02099v1, Table 5 (source https://arxiv.org/src/2409.02099) | m_14(T4), lower bound | 219 | 222 | 2026-12-25T15:57:54Z |
| Honold, Kiermaier, Landjev, arXiv:2409.02099v1, Table 5 | m_14(T4), upper bound | 228 | 222 | 2026-12-25T15:57:54Z |
| Kiermaier, online table https://www.algorithm.uni-bayreuth.de/en/research/Coding_Theory/PHG_arc_table/index.html (last modified 16 Jun 2021) | u = 14, best known size | 219 | 222 | 2026-12-25T15:58:18Z |

Fetch record: the-record-we-beat/TABLE_SNAPSHOT.md.

## Not claimed

- No exact value of m_14(T4) and no improved upper bound.
- No claim that 222 is the largest arc this search method can reach; the local search is heuristic.
- No other cell is claimed in this package. In particular m_14(S4), m_23(Z25), m_23(S5) and every other cell of this target are not claimed here; one object or table cell per claim. This package contains one object and claims only m_14(T4) >= 222.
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

> Main win, one cell only: object/T4_n14_k222_coords.txt lists 222 distinct canonical points of the projective Hjelmslev plane PHG(2,T4), T4 = F4[X; a->a^2]/(X^2), the skew ring, in the right-module convention, with at most 14 of them on any of the 336 lines, so m_14(T4) >= 222, which strictly improves the live lower bound m_14(T4) >= 219 in Table 5 of Honold, Kiermaier and Landjev, arXiv:2409.02099v1 (re-fetched by this skeptic on 2026-12-25 at 16:07:21Z) and does not exceed the published upper bound 228; this is not an exact value or an improved upper bound, and no other cell is claimed.

