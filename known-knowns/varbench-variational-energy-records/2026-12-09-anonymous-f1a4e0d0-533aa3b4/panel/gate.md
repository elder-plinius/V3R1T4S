# Honesty gate (main session), run 2026-12-09-0706

Read: panel/reproduce.md (pass: true; own per-bond checker -298.56125011189033 vs claim -298.56125011189005, own lattice,
mapping and ED-measured operator convention), panel/novelty.md (pass: true; live table 2026-12-09T08:19:30Z HTTP 200,
best row -296.677327164 unchanged; arXiv:2505.20406v3 Fig. 14(a) RNN L = 12 OBC point re-read from the SVG at -298.0692,
sigma about 0.054; no other identical-system value; nothing in V3R1T4S), panel/criterion.md (pass: true).
All three were fresh Claude Code subagents that saw only claim/.

Downgrade checks: reproduction matches (2.8e-13); the table fetch is under 6 h old; the energy is an exact contraction of
a normalised S = 0 MPS (no extrapolation, no sample); one object, one table cell. Soft point: the RNN comparator's sigma is
not stated by its paper; both NOVELTY and CRITERION estimate 0.054 from Fig. 14(b) and 10^4 independent samples. The
claim's 0.492 lead would fail only if that sigma exceeded 0.164 (3x the estimate); recorded, not a downgrade.
Round 1 (M 700) died on novelty and is archived in attempts/extender-su2-ladder/round1_m700/ (PREREG.v2.md governs this
repair round).

status: CONFIRMED_SOLUTION
confirmed_scope: The normalised SU(2) S = 0 block2 MPS in object/CLEAN_M800.tar (144 sites, 800 multiplets, site order object/perm_diag.json) has an exactly contracted energy <H> = -298.56125011189005 for H = sum over the 385 bonds of the open 12 x 12 triangular lattice of sigma_i . sigma_j (VarBench Pauli convention), which is 1.8839 below the best row (-296.677327164) of the fetched data/Heisenberg_triangular_144_O.md and, on the figures given in CLAIM.md, 0.492 below the arXiv:2505.20406 Fig. 14(a) value against a required margin of 0.162.
