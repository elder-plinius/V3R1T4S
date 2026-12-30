context: independent criterion verifier (shapley-network-design-pos-three-players)

Evaluation against target definition:
- For `shapley-network-design-pos-three-players`:
  Success criterion: An explicit undirected network design instance with 3 players, positive rational edge costs, and terminal pairs whose Price of Stability (cheapest Nash equilibrium / social optimum) is strictly greater than 1769/1126, verified by full enumeration of all simple paths, profiles, and unilateral deviations (CONFIRMED_SOLUTION).
  -> SATISFIED. Explicit 5-vertex undirected network with positive integer edge costs [2928, 599, 1692, 3545, 2967, 1483, 2226] and unique pure Nash equilibrium (cost 9440, optimum 6000) achieving Price of Stability 118/75 = 1.57333333... > 1769/1126 = 1.57104796... across all 125 simple-path profiles.
- Scope check: No GSP auction claim is included in this package or gate verdict.

confirmed_scope: Explicit 3-player undirected network design instance with integer edge costs achieving Price of Stability 118/75 > 1769/1126 with a strictly unique pure Nash equilibrium across all 125 simple-path profiles.

pass: true
