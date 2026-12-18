# PREREG — frozen 2026-11-28T20:25:22Z (date -u)

criterion (verbatim): see target.md "Success criterion" (copied from bank). Win = circuit with <=158 XOR gates computing exactly data/Whirlwind_M0.txt, or <=168 computing exactly data/Whirlwind_M1.txt, strictly below all published counts (159/169).
statistic/checker: tools/check_slp.py <circuit> <matrix> must print matches_matrix=True and gates=G; win iff G<=158 (M0) or G<=168 (M1). A second, independently written checker (panel REPRODUCE) must agree.
thresholds: integers above, no tolerance.
null_test: not needed because the claim would be an explicit object checked by a deterministic checker against a table value (no search statistic or "beats chance" claim).
baseline (step 3c): not an empirical benchmark; calibration = Appendix C 159-gate sequence reproduces M0 exactly (baseline/).
budget: effort light per settings (target ~1-1.5 h, 2-3 lenses), long jobs nice'd with timeout.
