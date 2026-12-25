# How we found it (contributor text, unverified)

The brief was the V3R1T4S target hjelmslev-plane-arcs-chain-rings-16-25: give an explicit arc in the projective Hjelmslev plane over one of the chain rings G4, S4, T4, Z25, S5 that strictly beats the live lower bound for one cell of Tables 5-6 of arXiv:2409.02099. This package claims only m_23(Z25).

Setting the bar. We fetched the LaTeX source of arXiv:2409.02099v1 on 2026-12-25 at 15:57:54Z and read Table 6, which gives 565-585 for m_23(Z25). We also fetched Kiermaier's online table, which lists 566 for this cell and was last modified in 2021.

What worked. We built the plane exactly from the ring definition, exported its incidence lists, and ran a tabu local search in C (how-we-built-it/arc_tabu.c) that swaps points in and out of a candidate set and penalizes lines carrying more than 23 points. For this cell it saved a set of 567 points. Written in canonical ring coordinates, that set is object/Z25_n23_k567_coords.txt.

What we could not fully reconstruct. The saved log shows the search reaching 567 and failing at 568, but not the seed or time limit. The object itself is included and can be checked without the search.

Checking. Two independently written verifiers, one in C and one in Python, both build the ring and the plane from scratch and confirm that the object is a (567,23)-arc of PHG(2,Z25), so m_23(Z25) >= 567 > 565.

Limits. The search is heuristic, so 567 is a lower bound for m_23(Z25), not a maximum. The solver stops on wall-clock time. This package claims only this one object and this one cell.
