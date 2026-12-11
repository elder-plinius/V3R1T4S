# How We Found It

*(contributor text, unverified)*

1. **Calibration & lifting:** Verified exact `a(1..6) = 1, 2, 4, 7, 13, 24` via HiGHS MILP and proved the middle-layer lifting lemma `a(n) >= a(n-1) + C(n-1, floor((n-1)/2))`, which lifts `a(8) >= 80` to `a(9) >= 150` and `a(10) >= 276` (matching Živković 2012).
2. **Non-lifted basin jump on `n = 10`:** A custom C++17 bitmask simulated-annealing + greedy-repair solver (`uf_search.cpp`, ~1.7M steps/s on `n = 10`) escaped the lifted `{3,4,5}` basin to an inclusion-maximal non-lifted union-free family of **284** subsets (`k3=2, k4=40, k5=242`) with near-uniform element frequencies (`137–138` per element).
3. **Independent verification & panel:** Checked independently by a bitmask verifier, a zero-dependency pure-Python frozenset verifier (`verify-it-yourself/verify.py`), and three independent skeptic contexts (combinatorial/tamper audit, definition/criterion audit, and OEIS/literature/PR prior-art audit).
