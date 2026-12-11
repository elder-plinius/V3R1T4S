# Method & Search Notes

- **Search:** C++17 bitmask penalty simulated annealing with greedy repair over nonempty subsets of `{1..10}` (`~1.7M steps/s`).
- **Structure of `union_free_n10_284.txt`:** 284 distinct nonempty subsets (`k=3: 2`, `k=4: 40`, `k=5: 242`); 236 proper-subset pairs (`max |P(S)| = 2`); inclusion-maximal (0 of the remaining 739 nonempty subsets can be added without violating union-freeness).
- **Dead angle logged:** Raw pairwise private-element LP/MILP relaxation (`LP(8) = 208.425`, HiGHS dual `195.0` vs Loo's `89`) is too weak for upper bounds without chain-clique / Loo-partition cuts.
