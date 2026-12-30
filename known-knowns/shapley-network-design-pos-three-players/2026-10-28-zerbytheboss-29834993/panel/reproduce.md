context: independent reproduction verifier (exact Fraction enumeration of 125 profiles)

Independent verification of the 3-player undirected Shapley network design instance:

1. Shapley 3-player network design instance (`object/improved_pos_instance_118_75.json`):
   - Undirected graph with 5 vertices (0, 1, 2, 3, 4) and 7 edges:
     c(0,1) = 2928, c(0,2) = 599, c(1,3) = 1692, c(1,4) = 3545, c(2,3) = 2967, c(2,4) = 1483, c(3,4) = 2226.
   - Commodity pairs: P1 (0, 1), P2 (2, 3), P3 (4, 1).
   - Each player has 5 simple paths, yielding 125 strategy profiles.
   - Full enumeration in exact rational arithmetic verifies:
     - Profile (0, 2, 0) corresponding to direct paths is the unique pure Nash equilibrium with social cost 9440.
     - Profile (4, 4, 3) is the unique social optimum with social cost 6000.
     - Price of Stability PoS = 9440 / 6000 = 118/75 = 1.57333333... > 1769/1126 = 1.57104796... (+193/84450).
     - Verified independently by two separate scripts (`verify-it-yourself/verify_certificate.py` and `how-we-built-it/independent_checker.py`) with identical counts.

pass: true
