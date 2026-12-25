# How we found it (contributor text, unverified)

The brief was the V3R1T4S target hjelmslev-plane-arcs-chain-rings-16-25: give an explicit arc in the projective Hjelmslev plane over one of the chain rings G4, S4, T4, Z25, S5 that strictly beats the live lower bound for one cell of Tables 5-6 of arXiv:2409.02099. This package claims only m_14(T4).

Setting the bar. We fetched the LaTeX source of arXiv:2409.02099v1 on 2026-12-25 at 15:57:54Z and read Table 5, which gives 219-228 for m_14(T4). We also fetched Kiermaier's online table, which lists 219 for this cell and was last modified in 2021.

What worked. We built the plane exactly from the ring definition, exported its incidence lists, and ran a tabu local search in C (how-we-built-it/arc_tabu.c) that swaps points in and out of a candidate set and penalizes lines carrying more than 14 points. For this cell it saved a set of 222 points. Written in canonical ring coordinates, that set is object/T4_n14_k222_coords.txt.

What we could not fully reconstruct. No stdout log, seed or time limit of the run that produced this arc was saved. The object itself is included and can be checked without the search.

Checking. Two independently written verifiers, one in C and one in Python, both build the ring and the plane from scratch and confirm that the object is a (222,14)-arc of PHG(2,T4), so m_14(T4) >= 222 > 219.

Limits. The search is heuristic, so 222 is a lower bound for m_14(T4), not a maximum. The solver stops on wall-clock time. This package claims only this one object and this one cell.
