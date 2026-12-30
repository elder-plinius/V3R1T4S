# PREREG — `shapley-network-design-pos-three-players`

- Frozen UTC time: 2026-10-29T03:00:00Z
- null_test: not needed because deterministic game-theoretic equilibrium and graph computation

## Hypotheses & Target (`shapley-network-design-pos-three-players`)
- Hypothesis 1 (p1 Calibration): Disser et al. 5-vertex instance has unique pure Nash equilibrium with cost 1769, optimum cost 1126, and exact ratio 1769/1126 approx 1.571048.
- Hypothesis 2 (p1 Potential-Optimal Family): 4-vertex family with parameter epsilon has unique potential minimum with ratio approaching 286/175 approx 1.634286 as epsilon -> 0.
- Hypothesis 3 (CONFIRMED_SOLUTION): Exact rational edge-cost LP optimization on 5-vertex topology yields an explicit 3-player instance whose Price of Stability strictly exceeds 1769/1126.

## Decision Rule
- If an explicit instance is verified with PoS > 1769/1126 via full path/profile/deviation checking by two independent checkers, record `CONFIRMED_SOLUTION`.
- Scope note: Any separate GSP auction investigation is excluded from this submission.
